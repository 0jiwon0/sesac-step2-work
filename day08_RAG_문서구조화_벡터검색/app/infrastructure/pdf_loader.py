"""PDF 읽기와 청크 나누기: PyPDFLoader 로 쪽마다 Document 를 받고, 재귀적 나누기(RecursiveCharacterTextSplitter)로 청크를 만듭니다."""

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.infrastructure.settings import CHUNK_OVERLAP, CHUNK_SIZE


def load_pages(pdf_path):
    """PDF 를 쪽마다 Document 하나로 읽어 리스트로 돌려줍니다. metadata 에 쪽(page, 0부터)과 파일 경로(source)가 붙습니다."""
    # TODO 1: PyPDFLoader 로 pdf_path 의 PDF 를 읽어 쪽별 Document 리스트를 돌려줍니다
    raise NotImplementedError("TODO 1: infrastructure/pdf_loader.py 의 load_pages 를 채웁니다")


def split_pages(pages):
    """쪽 Document 리스트를 청크 Document 리스트로 나눕니다. 청크는 원래 쪽의 metadata 를 그대로 가집니다."""
    # TODO 2: 설정의 청크 크기(CHUNK_SIZE)와 겹침(CHUNK_OVERLAP)으로 RecursiveCharacterTextSplitter 를 만들고, 쪽별 Document 를 청크로 나눠 돌려줍니다
    raise NotImplementedError("TODO 2: infrastructure/pdf_loader.py 의 split_pages 를 채웁니다")
