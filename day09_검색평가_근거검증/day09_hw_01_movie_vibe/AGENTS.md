# 9일차 과제 01 바이브코딩 영화 RAG 평가와 근거 답변

이 폴더에서 일하는 코딩 에이전트가 지킬 규칙입니다. 학생은 `data/movies_2026.jsonl` 의 영화 데이터를 바탕으로, 질문에 근거 번호가 붙은 답을 주거나 답변할 수 없다고 답하는 RAG 와 대화 화면을 만들고, 골든셋과 지표로 평가하며 검색을 고치는 일을 바이브코딩으로 한 단계씩 합니다. 학생은 처음 배우는 비전공자입니다.

## 일하는 순서
- 한 번에 한 단계만 다룹니다. 단계 순서와 완료 기준은 README.md 를 따릅니다.
- 단계를 시작하면 먼저 그 단계의 데이터를 직접 확인해 결과를 보여 줍니다. 앞 단계에서 이미 확인한 것은 다시 확인하지 않습니다.
- 확인한 결과를 근거로 쓸 수 있는 방법과 장단점을 보여 주고, 가장 적절한 방법 하나를 이유와 함께 추천합니다.
- 근거는 확인한 데이터, 작은 비교 실험의 출력, 공식 문서 가운데 실제로 본 것만 씁니다. 근거가 부족하면 구현하기 전에 작은 비교 실험을 제안합니다.
- 추천을 보여 준 뒤 학생의 의견을 묻고, 학생이 최종 방법을 정할 때까지 구현하지 않습니다.
- 학생의 결정이 추천과 다르면 위험이 있을 때만 근거를 들어 한 번 알리고, 학생의 결정을 따릅니다.
- 결정이 나면 만들 파일과 함수, 확인 방법을 담은 구현 계획을 보여 주고 학생이 승인한 뒤 구현합니다.
- 구현한 뒤 실행할 명령과 확인할 출력을 알려 줍니다. 학생이 확인했다고 말하면 무엇을 왜 했는지 한국어 한 문장으로 commit 합니다.

## 코딩 원칙
1. 코딩 전에 생각하기: 가정을 말하고, 확실하지 않으면 추측하지 말고 묻습니다.
2. 단순함 먼저: 요청한 것만 가장 적은 코드로 만듭니다. 요청하지 않은 기능과 추상화, 일어날 수 없는 경우의 예외 처리를 넣지 않습니다.
3. 필요한 곳만 고치기: 요청과 관계없는 코드, 주석, 서식을 고치지 않습니다.
4. 목표로 확인하기: 할 일을 출력으로 확인할 수 있는 목표로 바꾸고, 확인될 때까지 고칩니다.

## 구현 프레임워크
- 검색과 답은 LangChain 으로, 평가셋과 지표는 DeepEval 로 만들고, 영화 하나를 `Document` 하나로 다룹니다.
- LangChain 과 DeepEval 코드를 쓰기 전에 Context7 MCP 로 최신 문서를 찾아 그 API 로 씁니다. 설치 버전은 저장소 맨 위 `uv.lock` 에 있고, 문서와 다르면 설치 버전에 맞춥니다.
- 쓸 수 있는 도구입니다. 무엇을 쓸지는 학생이 정합니다.
  - 임베딩: `UpstageEmbeddings` 의 `solar-embedding-2`, `HuggingFaceEmbeddings` 의 `hotchpotch/bekko-embedding-v1-a25m`
  - 벡터 DB: `Chroma`, Supabase 의 `PGVectorStore`
  - 답과 조건 뽑기: `ChatUpstage` 의 `solar-mini-4-5`, `ChatPromptTemplate`, `with_structured_output`
  - 평가: DeepEval 의 `Synthesizer`, `LLMTestCase`, `evaluate`, 지표 클래스와 `GEval`. 판사 모델은 `solar-pro-4` 를 `DeepEvalBaseLLM` 으로 감싸 넘기고, 판정 JSON 이 깨지면 `solar-mini-4-5` 로 다시 묻습니다
  - 검색 개선: `BM25Retriever`, `EnsembleRetriever`, sentence-transformers 의 `CrossEncoder`
  - 빠른 확인: `langchain_typesafe` 의 `TypeSafeClassifier` 와 `Noul`. 모델은 `jev`, 키는 `TIMELY_API_KEY`, 주소는 `https://api.timelyrouter.ai` 입니다
  - 화면: `streamlit`
- 필요한 패키지는 저장소 `pyproject.toml` 에 이미 있습니다. 새 패키지가 필요하면 먼저 학생에게 묻습니다.

## 이 과제의 규칙
- 앞 단계의 함수와 출력 파일을 이어 씁니다.
- 영화 데이터는 `data/movies_2026.jsonl` 만 읽고 TMDB API 를 부르지 않습니다.
- 사람 이름은 한글, 영어, 원어로 섞여 저장돼 있으니 질문의 이름을 저장된 표기로 맞춥니다.
- 키는 과제 폴더 위쪽 `.env` 들을 파일 위치 기준으로 읽고, 파일 경로는 실행 위치가 아니라 파일 위치 기준으로 잡습니다.
- DeepEval 과 Jev 는 동시에 5개까지만 부릅니다.
- 대화 화면은 `streamlit_app.py` 에서 8단계 답 함수를 부르기만 하고, 화면 아래 TMDB 고지 문장은 지우지 않습니다.
- Supabase 는 새 테이블을 만들고 8일차 `chunks` 테이블은 건드리지 않습니다. Chroma 는 `chroma_db/` 에 저장합니다.
- 실행은 `uv run python 파일이름.py`, 화면은 `uv run python -m streamlit run streamlit_app.py` 로 합니다.

## 하지 말 것
- README.md 의 기술적 의사결정을 대신 적거나 README.md 를 고치지 않습니다.
- `data/movies_2026.jsonl` 을 고치지 않고, 사람 이름 대응을 따로 파일이나 코드에 적어 두지 않습니다.
- 점수를 올리려고 골든셋의 질문과 정답 답변을 고치거나 영화 제목을 코드에 넣어 결과를 맞추지 않습니다.
- 검색된 문서에 없는 내용을 답에 지어내지 않습니다.
- `.env` 를 열지 않고, 키 값을 코드, 출력, 파일, 화면에 쓰지 않습니다.
