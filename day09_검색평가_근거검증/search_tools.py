"""9일차 검색 도구: 의미 검색, 하이브리드 검색, 리랭킹, 검색 설정 4개.

노트북 03 에서 하나씩 만들어 본 검색 방법을 함수로 묶었습니다. 부록과 과제에서도 가져와 씁니다.
- store 를 비우면 drug_store.get_store() 로 의약품 안내문 테이블(drug_docs)에서 찾습니다.
- 하이브리드 검색은 PostgreSQL 전문 검색을 쓰므로 Supabase 의 PGVectorStore 에서만 됩니다.
- 리랭커 모델은 RERANK_MODEL 한 줄로 바꿉니다. 처음 부를 때 Hugging Face 에서 내려받습니다.
"""

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_postgres.v2.hybrid_search_config import HybridSearchConfig, reciprocal_rank_fusion
from langchain_upstage import ChatUpstage

from db_tools import load_env

RERANK_MODEL = "dragonkue/bge-reranker-v2-m3-ko"  # 리랭커 모델: bge-reranker-v2-m3 를 한국어 데이터로 더 학습한 모델(5억 6,800만 개 파라미터, 약 2.1GB)
CANDIDATES = 10  # 리랭킹 앞에 넉넉히 뽑는 후보 수
SETTINGS = ["기법 없음", "하이브리드만", "리랭킹만", "둘 다"]

KEYWORD_PROMPT = """[역할]
당신은 문서 검색을 돕는 검색어 작성자입니다.

[할 일]
질문 문장에서 낱말 1~2개를 골라 그대로 옮겨 적습니다. 찾을 문서에도 글자 그대로 적혀 있을 낱말을 고릅니다.
- 제품 이름, 병 이름, 성분 이름처럼 고유한 이름이 있으면 그 이름 하나만 고릅니다. 이름이 여럿이면 처음 나오는 이름을 고릅니다.
- 질문에 없는 낱말은 쓰지 않습니다.
- 낱말 끝에 붙은 조사(은, 는, 이, 가, 을, 를, 에, 에도)는 떼고 씁니다.

[출력 형식]
고른 낱말만 띄어쓰기로 구분해 한 줄로 씁니다. 따옴표와 문장 부호는 붙이지 않습니다."""

_llm = None  # 처음 make_keywords 를 부를 때 만듭니다
_reranker = None  # 처음 load_reranker 를 부를 때 내려받습니다


def make_keywords(question):
    """질문에서 문서에 글자 그대로 나올 핵심 낱말 1~2개를 Solar 로 뽑아 키워드 검색어로 돌려줍니다."""
    global _llm
    if _llm is None:
        load_env()  # 9일차 폴더와 그 위 폴더의 .env 를 읽습니다
        _llm = ChatUpstage(model="solar-mini-4-5", base_url="https://api.upstage.ai/v1", temperature=0)
    response = _llm.invoke([SystemMessage(KEYWORD_PROMPT), HumanMessage(question)])
    words = [word for word in response.content.split() if word in question]  # 질문에 없는 낱말은 버립니다
    return " ".join(words[:2])


def _store(store):
    """store 를 비웠으면 의약품 안내문 저장소를 돌려줍니다."""
    if store is None:
        from drug_store import get_store
        store = get_store()
    return store


def search_semantic(question, k=3, store=None, filter=None):
    """의미 검색(유사도 검색)으로 질문과 가까운 문서 k개를 돌려줍니다."""
    return _store(store).similarity_search(question, k=k, filter=filter)


def search_hybrid(question, keywords=None, k=3, store=None, filter=None):
    """키워드 검색과 의미 검색의 순위를 순위 합치기(RRF)로 합쳐 상위 k개를 돌려줍니다. keywords 를 비우면 make_keywords 로 만듭니다."""
    keywords = keywords or make_keywords(question)
    if not keywords:  # 키워드 검색어를 만들지 못했으면 의미 검색 결과를 그대로 돌려줍니다
        return search_semantic(question, k=k, store=store, filter=filter)
    config = HybridSearchConfig(tsv_lang="pg_catalog.simple",            # 낱말을 나누는 방식: 공백과 문장 부호로 나누고 조사를 떼지 않음
                                fts_query=keywords,                      # 키워드 검색어
                                fusion_function=reciprocal_rank_fusion,  # 두 순위를 합치는 방식: 순위 합치기
                                primary_top_k=10,                        # 의미 검색이 가져올 개수
                                secondary_top_k=10)                      # 키워드 검색이 가져올 개수
    return _store(store).similarity_search(question, k=k, filter=filter, hybrid_search_config=config)


def load_reranker():
    """리랭커 모델(크로스 인코더)을 한 번만 불러와 돌려줍니다."""
    global _reranker
    if _reranker is None:
        from sentence_transformers import CrossEncoder
        _reranker = CrossEncoder(RERANK_MODEL, max_length=512)  # 질문과 문서를 합쳐 512토큰까지 읽습니다
    return _reranker


def rerank(question, docs, top=3):
    """리랭커 모델로 질문과 문서마다 관련도 점수를 매겨, 점수가 높은 문서 top개를 돌려줍니다."""
    scores = load_reranker().predict([(question, doc.page_content) for doc in docs])
    order = sorted(range(len(docs)), key=lambda i: scores[i], reverse=True)
    return [docs[i] for i in order[:top]]


def retrieve(question, setting, k=3, store=None, filter=None):
    """검색 설정 4개 가운데 하나로 문서 k개를 찾습니다. setting 은 SETTINGS 의 이름 하나입니다."""
    if setting == "기법 없음":
        return search_semantic(question, k=k, store=store, filter=filter)
    if setting == "하이브리드만":
        return search_hybrid(question, k=k, store=store, filter=filter)
    if setting == "리랭킹만":
        return rerank(question, search_semantic(question, k=CANDIDATES, store=store, filter=filter), top=k)
    if setting == "둘 다":
        return rerank(question, search_hybrid(question, k=CANDIDATES, store=store, filter=filter), top=k)
    raise ValueError(f"setting 은 {SETTINGS} 가운데 하나입니다.")
