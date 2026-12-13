# PDF 검색 앱

오늘 노트북에서 실습한 RAG 흐름을 층으로 나누어 Streamlit 앱으로 만듭니다. 인덱싱(문서로 벡터 DB 구축)은 터미널 스크립트가, 검색과 답 생성은 Streamlit 화면이 맡습니다. 키와 DB 접속 주소(Connection string)는 8일차 폴더의 `.env` 에만 둡니다.

## 폴더 구조

```text
app/
├── README.md
├── __init__.py
├── presentation/                 사람이 쓰는 입구
│   ├── streamlit_app.py          검색 화면(제공)
│   └── build_db.py               벡터 DB 구축 스크립트(제공)
├── application/                  서비스
│   ├── build_service.py          벡터 DB 구축 서비스(TODO 4, 5)
│   └── search_service.py         검색과 답 생성 서비스(TODO 6, 7)
├── domain/                       값의 형식
│   └── models.py                 검색 결과 SearchHit(제도 이름 포함), 답 Answer(제공)
└── infrastructure/               외부 도구와 설정
    ├── settings.py               PDF 경로, 쪽 번호 대응표, 제도 이름 대응, 청크 크기, 테이블 이름, 모델, .env(제공)
    ├── pdf_loader.py             PDF 읽기와 청크 나누기(TODO 1, 2)
    ├── solar.py                  Solar 임베딩 모델과 채팅 모델(제공)
    └── vector_store.py           Supabase 연결, 테이블 만들기, store(TODO 3)
```

폴더마다 있는 `__init__.py` 는 그 폴더를 파이썬 패키지로 만드는 파일이라 고치지 않습니다.

## 층 구조

```text
presentation      streamlit_app.py    build_db.py
     │  서비스 함수를 호출합니다
     ▼
application       search_service.py   build_service.py
     │
     ├──────────▶ domain           models.py
     │  자료형을 만들고, 외부 도구를 호출합니다
     ▼
infrastructure    settings.py   pdf_loader.py   solar.py   vector_store.py
```

위층은 아래층을 가져다 쓰고, 아래층은 위층을 모릅니다. 그래서 화면을 바꾸거나(Streamlit 대신 다른 화면) 벡터 DB 를 바꿔도(Supabase 대신 다른 벡터 DB) 그 층의 파일만 고칩니다.

| 층 | 하는 일 | 가져다 쓰는 층 |
|---|---|---|
| presentation | 사람이 쓰는 입구입니다. 화면에 입력 칸, 제도 고르기, 검색 결과를 보이고, 터미널에서 벡터 DB 구축을 시작합니다 | application |
| application | 일의 순서를 정합니다. 벡터 DB 구축 서비스는 PDF 읽기부터 적재까지, 검색 서비스는 필터 조건 만들기, 검색, 답 생성을 차례로 합니다 | domain, infrastructure |
| domain | 앱이 주고받는 값의 형식(검색 결과, 답)을 정합니다. 외부 패키지를 쓰지 않습니다 | 없음 |
| infrastructure | 외부 도구(PDF 로더, Solar, Supabase)를 다루고 설정을 한 곳에 모읍니다 | 없음(같은 층의 설정만) |

벡터 DB 구축, 그리고 검색과 답 생성은 각각 아래 순서로 진행됩니다.

```text
벡터 DB 구축   PDF 읽기 → 청크 나누기 → 쪽 번호, 출처, 제도 이름 붙이기 → 임베딩(문서용) → app_chunks 테이블에 적재
검색과 답 생성 질문(과 고른 제도) → 임베딩(질문용) → 고른 제도의 청크 안에서 가까운 청크 k개(코사인 유사도, 쪽 번호) → 화면 → Solar 의 답(근거 번호)
```

이 앱은 문서 파싱(Document Parse) 대신 PyPDFLoader 로 PDF 의 글을 쪽마다 뽑고, 재귀적 나누기(RecursiveCharacterTextSplitter)로 청크를 만듭니다. 청크는 노트북의 `chunks` 테이블과 섞이지 않게 `app_chunks` 테이블에 둡니다.

## 메타데이터 필터링

메타데이터 필터링은 검색할 때 청크의 metadata 값(기업, 문서 종류, 쪽, 주제 등)에 조건을 걸어, 그 조건에 맞는 청크 안에서만 유사도 검색을 하는 것입니다. 유사도는 벡터가 얼마나 가까운지를 나타내고, 필터는 조건에 맞는 청크를 고릅니다. 다른 문서가 섞이지 않게 하거나 특정 쪽, 특정 주제만 찾을 때 씁니다.

- 이 앱은 청크마다 제도 이름을 metadata 의 `topic` 에 붙입니다(원본 25, 26쪽은 시차출퇴근, 49, 50쪽은 선택근무, 71, 72쪽은 재택·원격근무). 대응은 `infrastructure/settings.py` 의 `TOPICS` 한 곳에 있습니다.
- `topic` 은 `app_chunks` 테이블의 열(source, page 와 같이)로 둡니다. 열로 두면 Supabase 의 Table Editor 에서 바로 보이고, 거르는 조건이 단순합니다.
- 검색 화면에서 "제도 고르기"로 제도를 고르면 `{"topic": "선택근무"}` 같은 필터 딕셔너리를 `similarity_search_with_score` 의 `filter` 로 넘겨 그 제도의 청크 안에서만 찾습니다. "전체"를 고르면 거르지 않습니다.

## 실행 방법

두 명령 모두 8일차 폴더(`app` 폴더가 있는 곳)에서 실행합니다. `python -m` 으로 실행해야 8일차 폴더가 파이썬의 가져오기 경로에 들어가 `from app. ...` 가 동작하고, `.env` 와 `data/` 도 8일차 폴더의 것을 읽습니다.

```bash
uv run python -m app.presentation.build_db                              # 벡터 DB 구축
uv run python -m streamlit run app/presentation/streamlit_app.py       # 검색 화면
```

- 벡터 DB를 구축할 때는 `app_chunks` 테이블을 지우고 새로 만든 뒤 청크를 적재합니다. PDF 나 청크 크기를 바꾸면 다시 실행합니다.
- 기본 PDF 는 `data/together/flexible_work.pdf`(노트북 01 함께 따라 하기와 같은 문서)이고, 쪽 번호는 `data/together/pages.json` 대응표로 매뉴얼 원본 쪽으로 바꿉니다.
- 내 PDF 로 바꾸려면 `infrastructure/settings.py` 의 `PDF_PATH` 와 `PAGES_PATH` 를 고치고 `TOPICS` 를 `{}` 로 비웁니다(또는 내 PDF 의 쪽과 주제로 다시 적습니다). 대응표 파일이 없으면 PDF 안의 쪽(1부터)을 쓰고, `TOPICS` 가 비어 있으면 제도 고르기에 "전체"만 남습니다.

## TODO 정리

의존성이 적은 것부터(infrastructure → 벡터 DB 구축 서비스 → 검색 서비스) 파일별로 채웁니다. 코드의 `# TODO` 아래 단계 주석을 따라 작성합니다. 중간에 실행하면 아직 비어 있는 TODO 에서 `NotImplementedError` 로 멈추고 오류 메시지에 TODO 번호와 파일이 나오므로, 멈춘 위치로 남은 일을 확인할 수 있습니다. 화면, domain, 설정은 채워져 있습니다.

- [ ] 실행 준비: 8일차 폴더의 `.env` 에 `UPSTAGE_API_KEY` 와 `SUPABASE_DB_URL`(Supabase 세션 풀러의 DB 접속 주소)이 있는지 봅니다. 노트북 03 에서 쓴 파일과 같습니다. 값이 비어 있으면 실행할 때 `.env 파일에 ... 한 줄을 적고` 로 시작하는 안내가 나옵니다
- [ ] `infrastructure/pdf_loader.py` 구현: PDF 읽기와 청크 나누기
    - [ ] TODO 1 `load_pages`: PyPDFLoader 로 PDF 를 쪽마다 Document 하나로 읽기 `[노트북 01 함께 따라 하기 1-1]`
    - [ ] TODO 2 `split_pages`: 설정의 청크 크기와 겹침으로 RecursiveCharacterTextSplitter 를 만들어 쪽 Document 들을 청크로 나누기 `[노트북 01 함께 따라 하기 1-2, 1-3]`
- [ ] `infrastructure/vector_store.py` 구현: 청크 테이블을 가리키는 store
    - [ ] TODO 3 `open_store`: 엔진, Solar 임베딩 모델, 테이블 이름, 열로 둔 메타데이터(source, page, topic)로 PGVectorStore 만들기. 테이블을 만드는 `create_table` 은 제공합니다 `[노트북 03 준비 1-3 데이터베이스 연결]`
- [ ] `application/build_service.py` 구현: 벡터 DB 구축 서비스
    - [ ] TODO 4 `label_chunks`: 청크 metadata 의 page 를 원본 쪽 번호로, source 를 PDF 파일 이름으로 바꾸고, TOPICS 대응으로 제도 이름 topic 붙이기 `[노트북 01 함께 따라 하기 1-1, 1-4 / 노트북 03 기초 1-2]`
    - [ ] TODO 5 `build_vector_db`: PDF 읽기, 청크 나누기, 테이블 만들기를 차례로 호출하고 store.add_documents 로 적재하기 `[노트북 03 기초 1-3, 1-4 적재]`
    - [ ] 중간 확인: `uv run python -m app.presentation.build_db` 로 첫 청크, 적재한 청크 수, 테이블의 행 수가 나오는지 봅니다
- [ ] `application/search_service.py` 구현: 검색과 답 생성 서비스
    - [ ] TODO 6 `search`: 제도(topic)를 골랐으면 필터 딕셔너리를 만들어 similarity_search_with_score 의 filter 로 넘기고(메타데이터 필터링), 가까운 청크 k개의 1 - 거리로 코사인 유사도를 구해 SearchHit 에 담기 `[노트북 03 기초 2 유사도 검색과 메타데이터 필터링]`
    - [ ] TODO 7 `answer`: 근거 번호와 쪽 번호를 붙인 근거 글을 만들어 질문과 함께 보내고, 답 글과 쪽 번호를 Answer 에 담기. 시스템 프롬프트 `ANSWER_PROMPT` 는 제공합니다 `[노트북 03 기초 3-1~3-3 검색 결과로 답하기, 응용 3-1 쪽 번호가 붙은 답]`
- [ ] 실행 확인: `uv run python -m streamlit run app/presentation/streamlit_app.py` 로 연 화면에서 질문해 검색 결과와 쪽 번호가 나오는지, "Solar 로 근거 번호가 붙은 답 만들기"를 켜면 답 마지막 줄에 근거 번호가 붙는지 봅니다. 화면에 `app_chunks 테이블이 없습니다` 가 나오면 벡터 DB 구축을 먼저 실행합니다. topic 열을 더하기 전에 만든 `app_chunks` 테이블이 있으면 `Metadata column, topic, does not exist.` 가 나옵니다. 벡터 DB 구축을 다시 실행하면 테이블을 지우고 topic 열이 있는 테이블로 새로 만듭니다

## 확인할 것

마친 항목은 `[ ]` 안에 알파벳 `v`를 적어 `[v]`로 바꿉니다.

- [ ] 벡터 DB 구축 뒤 출력된 적재한 청크 수와 테이블의 행 수가 같습니다. Supabase 의 Table Editor 에서 `app_chunks` 테이블의 행 수로도 확인합니다
- [ ] 검색 화면에 아래 질문 3개를 넣고, 검색 결과 1위 청크의 쪽 번호가 질문에 대한 내용이 있는 쪽인지 봅니다
- [ ] 같은 질문으로 답을 만들고, 답 마지막 줄의 근거 번호가 가리키는 청크에 답의 내용이 있는지 봅니다
- [ ] 메타데이터 필터링: 셋째 질문을 "전체"로 한 번, "시차출퇴근"으로 한 번 찾습니다. "시차출퇴근"을 고르면 검색 결과가 모두 25, 26쪽 청크(제도 이름 시차출퇴근)인지, 유사도가 "전체"일 때보다 어떻게 달라지는지 봅니다

| 질문 | 내용이 있는 원본 쪽 |
|---|---|
| 출근 시간을 내가 고를 수 있는 제도가 있나요? | 25, 26쪽(시차출퇴근) |
| 선택근무에서 의무적으로 일해야 하는 시간대는 무엇인가요? | 49, 50쪽(선택근무) |
| 집에서 일하는 날은 보통 일주일에 며칠인가요? | 71쪽(재택·원격근무 기본모델) |

`data/together/flexible_work.pdf` 출처: 고용노동부, 「일·생활 균형을 위한 유연근무 활용 매뉴얼」, 2024. 10. 의 25, 26, 49, 50, 71, 72쪽 발췌. 국가가 업무상 작성해 공표한 공공저작물(저작권법 제24조의2)이라 출처를 밝혀 씁니다.
