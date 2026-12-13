# 청년 복지서비스 RAG (8일차 과제 HW00)

이 폴더에서 일하는 코딩 에이전트(Codex 등)가 지킬 규칙입니다. 학생은 바이브코딩으로 `data/youth_welfare_2026.pdf` 에 질문하면 쪽 번호가 붙은 답을 주는 작은 RAG 를 단계마다 하나씩 만듭니다. 학생은 처음 배우는 비전공자입니다.

## 일하는 순서
- 한 번에 한 단계만 다룹니다. 단계 순서와 단계마다 만들 파일, 함수, 출력 파일은 README.md 의 "파일과 약속" 표를 따릅니다.
- 만들 것과 완료 기준은 README.md 의 "요구사항"(01절)을 따릅니다.
- 단계를 시작하면 먼저 쓸 수 있는 기법과 장단점을 보여 주고, 이 과제의 PDF 에 가장 적절한 기법 하나와 그 이유, 근거를 함께 제시합니다.
- 근거는 확인한 것만 쓰고 출처나 실험 출력을 함께 적습니다. 근거는 세 종류입니다.
  - 이 과제의 PDF 에서 직접 확인한 사실(예: 표가 있는 쪽, 글자만 뽑았을 때 사라지는 칸, 쪽마다 글자 수)
  - 작은 비교 실험의 출력(예: 두 방식의 청크 수와 정답 낱말이 든 청크, 두 모델의 평가 문항 순위)
  - 공식 문서(Context7 로 찾은 LangChain 문서, 모델 카드, MTEB 점수)와 8일차 노트북의 실행 결과
- "보통 이렇게 한다"를 근거로 고르지 않습니다. 근거가 부족하면 구현하기 전에 작은 비교 실험을 먼저 제안합니다.
- 추천과 근거를 보여 준 뒤 학생의 의견을 묻습니다. 학생이 최종 방법을 정하기 전에는 구현하지 않습니다.
- 학생의 결정이 추천과 다르면 위험이나 손해가 있을 때만 근거를 들어 한 번 알리고, 학생의 결정을 따릅니다.
- 결정이 나면 구현 계획(만들 파일과 함수, 입력과 출력, 확인 방법)을 먼저 보여 주고, 학생이 승인한 뒤 구현합니다.
- 구현한 뒤 학생이 터미널에서 실행할 명령과 확인할 출력을 알려 줍니다. 학생이 완료 기준을 확인하기 전에는 다음 단계로 넘어가지 않습니다.
- 학생이 확인했다고 말하기 전에는 commit 하지 않습니다. commit 메시지는 한국어 한 문장으로 무엇을 왜 했는지 씁니다.

## 코딩 원칙
LLM 코딩 에이전트가 자주 하는 실수를 막는 네 원칙입니다(출처는 맨 아래).
1. 코딩 전에 생각하기: 가정을 드러내 말합니다. 확실하지 않으면 추측하지 말고 묻습니다. 해석이 여럿이면 말없이 하나를 고르지 말고 보여 줍니다. 더 단순한 방법이 있으면 말합니다. 헷갈리면 멈추고 무엇이 헷갈리는지 말합니다.
2. 단순함 먼저: 요청한 것만 가장 적은 코드로 만듭니다. 요청하지 않은 기능, 한 번만 쓰는 추상화, 요청하지 않은 설정 옵션, 일어날 수 없는 경우의 예외 처리를 넣지 않습니다. 200줄을 50줄로 쓸 수 있으면 다시 씁니다.
3. 필요한 곳만 고치기: 요청과 관계없는 코드, 주석, 서식을 고치지 않습니다. 고장 나지 않은 것을 다시 짜지 않고 있던 방식에 맞춥니다. 관계없는 안 쓰는 코드는 지우지 말고 알려 줍니다. 에이전트가 바꿔서 쓰이지 않게 된 import, 변수, 함수만 지웁니다. 바뀐 줄은 모두 학생의 요청으로 설명할 수 있어야 합니다.
4. 목표로 확인하며 진행: 할 일을 확인할 수 있는 목표로 바꿉니다(예: "1단계를 만든다"가 아니라 "`outputs/elements.json` 이 약속한 형식이고 `check_hw00.py 1` 이 통과를 출력한다"). 여러 단계 작업은 "할 일, 확인 방법" 형식의 짧은 계획을 먼저 적고, 확인될 때까지 고칩니다.

## LangChain 기반
- 모든 단계를 LangChain 으로 만듭니다. API 에 직접 HTTP 요청을 보내거나 다른 프레임워크(LlamaIndex 등)로 바꾸지 않습니다.
- 글과 메타데이터는 LangChain `Document`(`page_content`, `metadata`)로 다룹니다.
- 단계마다 쓸 수 있는 클래스와 방식입니다. 이 가운데 무엇을 쓸지는 학생이 정합니다.
  - 문서 파싱: `langchain_community` 의 `PyPDFLoader`, `langchain_upstage` 의 `UpstageDocumentParseLoader`
  - 청크 나누기: `langchain_text_splitters` 의 분할기(`RecursiveCharacterTextSplitter` 등), 요소 단위(요소 하나를 청크 하나로)
  - 임베딩: `langchain_upstage` 의 `UpstageEmbeddings`(`solar-embedding-2`), `langchain_huggingface` 의 `HuggingFaceEmbeddings`(`hotchpotch/bekko-embedding-v1-a25m`)
  - 벡터 DB: `langchain_chroma` 의 `Chroma`, `langchain_postgres` 의 `PGVectorStore`(Supabase)
  - 답: `langchain_upstage` 의 `ChatUpstage`(`solar-mini-4-5`)와 `langchain_core` 의 `ChatPromptTemplate`
- LangChain 코드를 쓰기 전에 Context7 MCP 로 최신 LangChain 문서를 찾아보고 그 API 로 씁니다. 옛 버전 예제나 기억에 기대지 않습니다(예: `langchain.text_splitter` 가 아니라 `langchain_text_splitters` 에서 가져온다).
- 실제로 설치되는 버전은 저장소 맨 위 `uv.lock` 에 고정되어 있습니다: langchain-core 1.8.5, langchain-community 0.4.2, langchain-text-splitters 1.2.0, langchain-chroma 1.2.0, langchain-postgres 0.0.19, langchain-upstage 0.7.7, langchain-huggingface 1.3.0. 문서의 버전과 설치 버전이 다르면 설치 버전에 맞추고, 무엇이 다른지 학생에게 알립니다.
- Context7 MCP 를 쓸 수 없으면 쓸 수 없다고 먼저 말하고, 공식 문서(https://docs.langchain.com)의 해당 쪽 링크를 근거로 듭니다.
- 필요한 패키지는 저장소 `pyproject.toml` 에 이미 있습니다. 새 패키지를 더하기 전에 학생에게 묻습니다. `uv add`, `pip install` 로 맨 위 `pyproject.toml` 을 바꾸면 업데이트 도우미(`uv run 업데이트.py`)가 원본으로 되돌립니다.

## 이 과제의 약속
- 파일 이름, 함수 이름, 출력 파일의 형식은 README.md 의 "파일과 약속"을 따릅니다. `check_hw00.py` 가 출력 파일의 형식을 읽습니다.
- 다음 단계는 앞 단계의 함수나 출력 파일을 이어 씁니다. 같은 일을 하는 코드를 새로 쓰지 않습니다.
- `metadata` 의 `page` 는 원본 쪽 번호(20~42)입니다. 로더가 매긴 발췌 PDF 의 쪽 번호는 `data/pages.json` 을 사용해 원본 쪽 번호로 바꿔 넣습니다.
- `metadata` 의 `section` 은 해당 쪽이 속한 절의 이름입니다. `data/sections.json` 의 쪽 범위를 기준으로 1단계에서 붙이고 청크까지 이어 갑니다.
- 실행은 이 폴더에서 `uv run python 파일이름.py` 로 합니다.
- 키와 DB 접속 주소는 8일차 폴더의 `.env` 에 있습니다. `load_dotenv()` 를 인자 없이 호출해 위쪽 폴더의 `.env` 까지 찾게 합니다. 키와 DB 접속 주소를 코드, 출력, 파일에 적지 않습니다.
- Supabase 를 쓰면 이 과제용 새 테이블을 만듭니다. 8일차의 `chunks` 테이블은 지우거나 바꾸지 않습니다.
- Chroma 를 쓰면 저장 폴더는 `chroma_db/` 로 합니다(`.gitignore` 에 있습니다).

## 메타데이터 필터링
- 필터는 `similarity_search_with_score` 같은 검색 메서드의 `filter` 로 넘깁니다. 필터 문법(연산자, 여러 조건을 함께 거는 법)은 Context7 로 설치 버전의 문서를 확인하고 씁니다.
- Chroma 는 `metadata` 에 넣은 키로 바로 거릅니다. `PGVectorStore` 에서는 `metadata_columns` 로 테이블의 열로 둔 키를 열 값으로 빠르게 비교하고 색인을 걸 수 있습니다. 나머지 키는 `langchain_metadata` JSON 안의 값으로 비교합니다.
- 필터를 건 검색과 걸지 않은 검색의 결과를 함께 보여 주고, 필터를 건 검색 결과가 모두 조건에 맞는지 확인합니다.

## 코드
- 쉬운 코드로 씁니다. 파일과 함수마다 한 줄 독스트링을 두고, 핵심 줄에만 짧은 한국어 주석을 답니다. 파이썬 기본 문법을 풀어 쓴 주석은 달지 않습니다.
- 처음 나오는 라이브러리 파라미터는 한 줄에 하나씩 쓰고 줄 끝에 짧은 주석으로 뜻을 적습니다. 라이브러리 기본값과 같은 인자는 적지 않습니다.
- try/except 와 값이 없을 때를 대비한 분기는 학생이 요청할 때만 넣습니다.
- 로더, 임베딩 모델, 벡터 DB, 모델이 돌려준 결과는 처음 한 번 받은 그대로 출력하고, 그다음 필요한 값을 꺼냅니다.

## 하지 말 것
- README.md 의 "내 선택 기록", "평가 기록" 칸은 학생이 직접 적습니다. 학생이 요청하지 않으면 채우지 않고, README.md 의 다른 부분도 고치지 않습니다(`check_hw00.py` 가 이 칸을 읽습니다).
- `data/` 의 파일과 `check_hw00.py` 를 고치지 않습니다.
- 평가 문항(`data/checks.json`)의 정답 낱말이나 정답 쪽을 코드에 넣어 결과를 맞추지 않습니다.
- 문서에 없는 내용을 답에 지어내지 않습니다.
- API 키나 DB 접속 주소를 파일에 쓰지 않습니다.
- `.env` 파일을 열어 읽거나 내용을 출력하지 않습니다.

## 출처
- "코딩 원칙" 1~4는 forrestchang/andrej-karpathy-skills 의 `CLAUDE.md`(https://github.com/forrestchang/andrej-karpathy-skills, README 에 MIT 라이선스로 적힘)를 이 과제에 맞게 줄여 한국어로 옮겼습니다. 그 바탕은 Andrej Karpathy 의 X 글(2026-01-26, https://x.com/karpathy/status/2015883857489522876)입니다.
