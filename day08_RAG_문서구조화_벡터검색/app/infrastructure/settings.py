"""앱 설정: 적재할 PDF, 쪽 번호 대응표, 제도 이름 대응표, 청크 크기, 테이블 이름, 모델 이름과 .env 의 키를 한 곳에 모읍니다.

내 PDF 로 바꾸려면 PDF_PATH 와 PAGES_PATH 를 고치고 TOPICS 를 {} 로 비운 뒤 벡터 DB 구축을 다시 실행합니다.
대응표 파일이 없으면 PDF 쪽(1부터)을 쓰고, TOPICS 가 비어 있으면 청크에 제도 이름을 붙이지 않습니다.
"""

import json
import os
from pathlib import Path

from dotenv import load_dotenv

PDF_PATH = "data/together/flexible_work.pdf"  # 적재할 PDF(8일차 폴더를 기준으로 한 경로)
PAGES_PATH = "data/together/pages.json"  # PDF 쪽(문자열)에서 원본 문서 쪽으로 가는 대응표 파일

PAGE_NUMBERS = {}  # 대응표 파일이 없으면 빈 딕셔너리로 두어 PDF 쪽을 씁니다
if Path(PAGES_PATH).exists():
    PAGE_NUMBERS = json.loads(Path(PAGES_PATH).read_text(encoding="utf-8"))

TOPICS = {25: "시차출퇴근", 26: "시차출퇴근", 49: "선택근무", 50: "선택근무", 71: "재택·원격근무", 72: "재택·원격근무"}  # 원본 쪽에서 제도 이름(metadata 의 topic)으로 가는 대응
TOPIC_NAMES = []  # 검색 화면에서 고를 제도 이름(중복 없이 나온 순서대로)
for name in TOPICS.values():
    if name not in TOPIC_NAMES:
        TOPIC_NAMES.append(name)

CHUNK_SIZE = 300  # 청크 하나의 최대 글자 수
CHUNK_OVERLAP = 50  # 이웃한 청크가 나눠 갖는 글자 수(겹침)

TABLE_NAME = "app_chunks"  # 청크를 저장할 테이블 이름. 노트북의 chunks 테이블과 섞이지 않게 따로 둡니다
VECTOR_SIZE = 1024  # solar-embedding-2 벡터의 숫자 개수
TOP_K = 3  # 검색 화면의 찾을 청크 수 기본값(상위 k)

BASE_URL = "https://api.upstage.ai/v1"
EMBEDDING_MODEL = "solar-embedding-2"
CHAT_MODEL = "solar-mini-4-5"

load_dotenv(".env", override=True)  # 8일차 폴더의 .env 를 읽습니다
API_KEY = os.getenv("UPSTAGE_API_KEY")
DB_URL = os.getenv("SUPABASE_DB_URL")  # DB 접속 주소. 비밀번호가 들어 있어 .env 에만 둡니다
