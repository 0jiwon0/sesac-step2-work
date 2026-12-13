"""벡터 DB 구축 스크립트(인덱싱): 설정의 PDF 를 청크로 나눠 Supabase 의 청크 테이블에 적재하고, 첫 청크와 행 수를 출력합니다.

8일차 폴더에서 실행합니다: uv run python -m app.presentation.build_db
"""

from app.application import build_service

if __name__ == "__main__":
    print("적재할 PDF:", build_service.PDF_PATH)
    chunks = build_service.build_vector_db()

    print(chunks[0])  # 첫 청크를 받은 그대로 출력합니다
    print()
    print(f"적재한 청크 {len(chunks)}개, 테이블의 행 수 {build_service.count_chunks()}개")
