"""검색과 답 생성 서비스: 질문과 가까운 청크를 찾고, 원하면 그 청크만 근거로 Solar 에서 근거 번호가 붙은 답을 받습니다."""

from langchain_core.messages import HumanMessage, SystemMessage

from app.domain.models import Answer, SearchHit
from app.infrastructure.settings import PDF_PATH, TABLE_NAME, TOP_K, TOPIC_NAMES  # PDF_PATH, TOP_K, TOPIC_NAMES 는 화면이 보여 주는 설정 값입니다
from app.infrastructure.solar import make_chat_model
from app.infrastructure.vector_store import connect_engine, count_rows, open_store

ANSWER_PROMPT = """[역할]
당신은 문서 안내 챗봇입니다.

[할 일]
사용자가 보낸 [근거]에 적힌 내용만으로 질문에 답합니다. 근거에 없는 내용은 "근거에 없습니다"라고 답합니다.

[출력 형식]
마지막 줄에 "근거: " 뒤에 사용한 근거 번호를 적습니다."""


def connect():
    """검색에 쓸 store 와 Solar 채팅 모델을 만듭니다. 청크 테이블이 없으면 벡터 DB 구축부터 하라고 알립니다."""
    if count_rows() is None:
        raise ValueError(f"{TABLE_NAME} 테이블이 없습니다. 8일차 폴더에서 uv run python -m app.presentation.build_db 를 먼저 실행합니다.")
    return open_store(connect_engine()), make_chat_model()


def search(store, question, k, topic=None):
    """질문과 가까운 청크 k개를 찾아 SearchHit 리스트로 돌려줍니다. topic 을 주면 그 제도의 청크 안에서만 찾습니다(메타데이터 필터링)."""
    # TODO 6: 질문과 가까운 청크를 찾아 SearchHit 리스트로 돌려줍니다
    # 1) topic 이 있으면 metadata 의 topic 이 입력한 topic 과 같은 행만 고르는 필터 딕셔너리를, 없으면 None 을 만듭니다
    # 2) store 의 similarity_search_with_score 에 질문, k, 필터를 넘겨 가까운 청크 k개를 (청크, 거리) 짝으로 받습니다
    # 3) 짝마다 청크 글, 출처, 쪽 번호, 제도 이름, 유사도(1 - 거리)를 담은 SearchHit 를 만들어 리스트에 모읍니다
    raise NotImplementedError("TODO 6: application/search_service.py 의 search 를 채웁니다")


def answer(llm, question, hits):
    """검색 결과만 근거로 Solar 에서 답을 받아 Answer 로 돌려줍니다."""
    # TODO 7: 검색 결과로 근거 글을 만들어 질문과 함께 보내고, 답 글과 쪽 번호를 Answer 로 돌려줍니다
    # 1) 검색 결과마다 근거 번호(1부터)와 쪽 번호를 적은 머리 줄 아래에 청크 글을 붙이고, 결과 사이에 빈 줄을 두어 이어 근거 글을 만듭니다
    # 2) ANSWER_PROMPT 를 시스템 프롬프트로, 근거 글과 질문을 사용자 메시지로 보내 답을 받습니다
    # 3) 검색 결과의 쪽 번호를 중복 없이 나온 순서대로 모아 답 글과 함께 Answer 로 돌려줍니다
    raise NotImplementedError("TODO 7: application/search_service.py 의 answer 를 채웁니다")
