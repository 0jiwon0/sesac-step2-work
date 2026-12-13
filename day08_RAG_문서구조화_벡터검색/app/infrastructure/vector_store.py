"""벡터 저장소: Supabase(PostgreSQL 과 pgvector)에 연결하고, 청크 테이블을 만들고, 그 테이블을 가리키는 store 를 엽니다."""

import psycopg
from langchain_postgres import Column, PGEngine, PGVectorStore

from app.infrastructure.settings import DB_URL, TABLE_NAME, VECTOR_SIZE
from app.infrastructure.solar import make_embeddings


def plain_db_url():
    """.env 의 DB 접속 주소를 postgresql:// 로 시작하고 ? 뒤 옵션이 없는 형식으로 돌려줍니다."""
    if not DB_URL:
        raise ValueError(".env 파일에 SUPABASE_DB_URL=DB 접속 주소 한 줄을 적고 저장한 뒤 다시 실행합니다.")
    url = DB_URL.split("?")[0]  # ? 뒤 옵션(sslmode 등)은 LangChain 접속 방식에 맞지 않아 잘라 냅니다
    for prefix in ("postgresql+asyncpg://", "postgres://"):
        if url.startswith(prefix):
            url = "postgresql://" + url[len(prefix):]
    return url


def connect_engine():
    """DB 접속 주소로 Supabase 에 연결하는 엔진을 만듭니다."""
    url = plain_db_url()
    return PGEngine.from_connection_string("postgresql+asyncpg://" + url[len("postgresql://"):])  # LangChain 은 asyncpg 로 접속하는 주소 형식을 씁니다


def create_table(engine):
    """청크 테이블을 새로 만듭니다. 같은 이름의 테이블이 있으면 지우고 만들므로 그 안의 행도 함께 지워집니다."""
    engine.init_vectorstore_table(
        table_name=TABLE_NAME,                                                   # 만들 테이블 이름
        vector_size=VECTOR_SIZE,                                                 # 벡터 칸에 담을 숫자 개수
        metadata_columns=[Column("source", "TEXT"), Column("page", "INTEGER"), Column("topic", "TEXT")],  # 열로 따로 둘 메타데이터(출처, 쪽 번호, 제도 이름). 열로 두면 테이블에서 바로 보이고 메타데이터 필터링 조건이 단순합니다
        overwrite_existing=True,                                                 # 같은 이름의 테이블이 있으면 지우고 만듦
    )


def open_store(engine):
    """청크 테이블을 가리키는 store 를 만듭니다. 적재(add_documents)와 검색(similarity_search_with_score)에 씁니다."""
    # TODO 3: 엔진, Solar 임베딩 모델(make_embeddings), 테이블 이름(TABLE_NAME), 열로 둔 메타데이터(source, page, topic)로 PGVectorStore 를 만들어 돌려줍니다
    raise NotImplementedError("TODO 3: infrastructure/vector_store.py 의 open_store 를 채웁니다")


def count_rows():
    """청크 테이블의 행 수를 돌려줍니다. 테이블이 없으면 None 입니다."""
    with psycopg.connect(plain_db_url()) as connection:
        table = connection.execute("SELECT to_regclass(%s)", ["public." + TABLE_NAME]).fetchone()[0]  # 테이블이 없으면 None
        if table is None:
            return None
        return connection.execute(f"SELECT count(*) FROM {TABLE_NAME}").fetchone()[0]
