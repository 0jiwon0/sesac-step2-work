"""벡터 DB 구축 서비스(인덱싱): PDF 를 읽어 청크로 나누고, 쪽 번호, 출처, 제도 이름을 붙여 벡터 DB(Supabase 의 청크 테이블)에 적재합니다."""

from pathlib import Path

from app.infrastructure.pdf_loader import load_pages, split_pages
from app.infrastructure.settings import PAGE_NUMBERS, PDF_PATH, TOPICS
from app.infrastructure.vector_store import connect_engine, count_rows, create_table, open_store


def label_chunks(chunks):
    """청크마다 metadata 의 page 를 쪽 번호로, source 를 PDF 파일 이름으로 바꾸고, 제도 이름(topic)을 붙여 돌려줍니다."""
    # TODO 4: 청크마다 쪽 번호와 출처를 바꾸고 제도 이름을 붙입니다
    # 1) metadata 의 page 에 1을 더해 PDF 쪽(1부터)을 구합니다
    # 2) PAGE_NUMBERS 대응표에 문자열로 된 PDF 쪽 번호가 있으면 대응하는 원본 쪽 번호를, 없으면 PDF 쪽 번호를 그대로 page 에 넣습니다
    # 3) metadata 의 source 를 경로에서 파일 이름만 남긴 값으로 바꿉니다
    # 4) 원본 쪽 번호가 TOPICS 대응표에 있으면 metadata 의 topic 에 대응하는 제도 이름을 넣습니다
    raise NotImplementedError("TODO 4: application/build_service.py 의 label_chunks 를 채웁니다")


def build_vector_db():
    """설정의 PDF 로 청크를 만들고, 청크 테이블을 새로 만든 뒤 적재합니다. 적재한 청크 리스트를 돌려줍니다."""
    # TODO 5: PDF 를 청크로 만들고 테이블을 새로 만든 뒤 청크를 적재합니다
    # 1) load_pages, split_pages, label_chunks 를 차례로 호출해 PDF_PATH 의 PDF 를 쪽 번호, 출처, 제도 이름이 붙은 청크로 만듭니다
    # 2) connect_engine 으로 엔진을 만들고, create_table 로 테이블을 새로 만든 뒤, open_store 로 store 를 엽니다
    # 3) store 의 add_documents 로 청크를 적재하고 청크 리스트를 돌려줍니다
    raise NotImplementedError("TODO 5: application/build_service.py 의 build_vector_db 를 채웁니다")


def count_chunks():
    """청크 테이블의 행 수를 돌려줍니다. 테이블이 없으면 None 입니다."""
    return count_rows()
