"""Solar 모델: 청크와 질문을 벡터로 바꾸는 임베딩 모델과, 근거로 답을 만드는 채팅 모델을 만듭니다."""

from langchain_upstage import ChatUpstage, UpstageEmbeddings

from app.infrastructure.settings import API_KEY, BASE_URL, CHAT_MODEL, EMBEDDING_MODEL


def make_embeddings():
    """solar-embedding-2 임베딩 모델을 만듭니다. 적재할 때 청크는 문서용 모델로, 검색할 때 질문은 질문용 모델로 임베딩합니다."""
    if not API_KEY:
        raise ValueError(".env 파일에 UPSTAGE_API_KEY=키 한 줄을 적고 저장한 뒤 다시 실행합니다.")
    return UpstageEmbeddings(model=EMBEDDING_MODEL,  # 임베딩 모델 이름(용도에 따라 뒤에 -query 또는 -passage 를 붙여 호출)
                             base_url=BASE_URL,      # 수업에서 쓰는 API 주소(이 버전의 기본값 .../v1/solar 가 아님)
                             api_key=API_KEY)        # .env 에서 읽은 키


def make_chat_model():
    """근거로 답을 만들 Solar 채팅 모델을 만듭니다. 같은 질문에 같은 답이 나오게 temperature 를 0으로 둡니다."""
    return ChatUpstage(model=CHAT_MODEL,   # 답을 만들 채팅 모델 이름
                       base_url=BASE_URL,  # 수업에서 쓰는 API 주소
                       api_key=API_KEY,    # .env 에서 읽은 키
                       temperature=0)      # 답의 무작위성(0 이면 되도록 같은 답)
