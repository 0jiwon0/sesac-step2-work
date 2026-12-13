# 8일차 과제 HW03 바이브코딩 영화 검색

TMDB(The Movie Database) API 로 2026년 개봉 영화를 모아 벡터 DB 로 만들고, 대화로 물으면 줄거리의 뜻과 조건(장르, 개봉 월, 평점 등)으로 영화를 찾아 추천하는 Streamlit 대화 화면을 바이브코딩으로 만듭니다. API 키 발급부터 화면까지 단계마다 가장 적절한 방법과 근거를 Codex 에 묻고, 내 의견을 더해 내가 정한 뒤 구현합니다. 막히면 강사에게 질문합니다.

## 01. 요구사항

- **대상 사용자:** 주말에 볼 2026년 개봉 영화를 고르는 사람
- **해결할 문제:** 제목을 몰라 "우주가 배경인 이야기", "봄에 나온 로맨스"처럼 떠오르는 대로는 영화를 찾기 어렵습니다
- **핵심 기능:** 대화로 물으면 질문에서 조건을 뽑아 줄거리의 뜻과 조건으로 영화를 찾고, 찾은 영화만 근거로 제목이 붙은 추천 답을 줍니다
- **완료 기준:** 모은 2026년 개봉 영화 30편 이상으로 대화 화면에서 질문 3개를 물었을 때 조건에 맞는 영화 카드와 추천 답이 보이고, `check_hw03.py` 가 1~8단계를 모두 "통과"로 출력합니다

## 02. 단계마다 하는 일

1~7단계는 모두 아래 순서로 진행합니다. 단계마다 파이썬 파일 하나가 생기고, 다음 단계는 앞 단계의 함수나 출력 파일을 이어 씁니다. 단계가 바뀌면 새 채팅을 엽니다.

1. **유도 질문:** 그 단계의 "에이전트에게 물어볼 것"을 내 말로 묻습니다
2. **추천과 근거:** 받은 추천의 근거가 실제로 확인한 것(받은 데이터에서 본 사실, 작은 비교 실험, 공식 문서와 노트북 결과)인지 봅니다. "보통 이렇게 한다"는 근거가 아닙니다
3. **내 의견:** 동의하는 점, 다르게 보는 점, 내 목적이나 제약(호출 수, 비용, 속도, 보여 주고 싶은 기능)을 정리합니다
4. **최종 결정:** 쓸 방법을 내가 정합니다. 추천과 달라도 됩니다. 2~4를 그 단계의 **내 선택 기록** 칸에 적습니다
5. **구현 계획:** 만들 파일과 함수, 입력과 출력, 확인 방법을 먼저 받아 읽고 승인합니다(계획 모드 `/plan` 도 됩니다)
6. **구현과 확인:** 내가 터미널에서 실행해 완료 기준을 확인합니다. 기대와 다르면 지금 결과, 기대한 결과, 고칠 곳을 적어 다시 요청합니다
7. **commit:** 이 폴더의 터미널에서 `git status` 로 올라갈 파일을 보고 commit 합니다. `.env` 로 시작하는 파일이 보이면 멈추고 강사에게 알립니다. 메시지는 무엇을 왜 했는지 한 문장으로 씁니다(예: `2단계 수집: 2026년 개봉 영화를 한국어 줄거리로 5쪽 받아 movies.json 저장`)

기록 칸은 칸 이름 뒤에 적고, 길면 다음 줄에 들여 써도 됩니다. 근거에는 무엇을 확인했는지와 그 결과(숫자, 출력, 문서 링크)를 적습니다. API 키 값은 적지 않습니다.

## 03. 미션

같은 영화 데이터로 서로 다른 능력을 연습합니다. 어느 미션을 필수로 할지는 강사가 정하며 아래 "기본안"은 바뀔 수 있습니다. `check_hw03.py` 는 기본안 기준으로 확인합니다.

| 미션 | 연습하는 것 | 하는 단계 | 기본안 |
|---|---|---|---|
| A 의미 검색 | 낱말이 아니라 줄거리의 뜻으로 영화를 찾기 | 5단계 | 필수 |
| B 메타데이터 필터링 | 조건 하나(장르, 개봉 월, 평점 이상, 원어 등)를 걸어 찾고 필터 없이 찾은 결과와 비교하기 | 5단계 | 필수 |
| C 조건 여러 개 묶기 | `$and`, `$or` 로 조건 두 개 이상을 함께 걸기(범위, 목록 조건 포함) | 5단계 | 필수 |
| D 질문에서 조건 뽑기 | LLM 구조화 출력으로 대화 질문에서 검색어와 필터 조건을 뽑기 | 6단계 | 필수 |
| E 근거가 붙은 추천 답 | 검색한 영화만 근거로 영화 제목이 붙은 추천 답 만들기 | 6, 7단계 | 필수 |
| F 비교 | 두 벡터 DB 또는 두 임베딩 모델의 결과를 같은 질문으로 비교하기 | 7단계 뒤(13절) | 선택 |

메타데이터 필터링은 Document 의 `metadata` 값(장르, 개봉 월, 평점, 투표 수, 원어 등)에 조건을 걸어 그 조건에 맞는 영화 안에서만 찾는 것입니다. 예를 들어 "봄에 개봉한 사랑 이야기"는 "사랑 이야기"를 뜻으로 찾고, "봄에 개봉"은 개봉 월 3~5월이라는 조건으로 거릅니다.

## 04. 파일과 약속

| 파일 | 하는 일 |
|---|---|
| `AGENTS.md` | Codex 가 이 폴더에서 지킬 규칙(선택지와 근거를 먼저 보이고 내 결정 기다리기, 키 다루기, 데이터 API 호출, LangChain 으로 만들기, Context7 로 최신 문서 찾기, 아래 약속 지키기) |
| `check_hw03.py` | `outputs/` 의 파일, `streamlit_app.py`, 이 README 의 기록 칸으로 단계마다 확인합니다. API 를 호출하지 않습니다. 고치지 않습니다 |
| `data/SOURCE.md` | 데이터 출처. 대화 화면 아래에도 같은 출처 한 줄을 둡니다 |
| `outputs/` | 단계마다 결과 파일을 저장하는 폴더 |

단계 파일은 이 폴더에 만들고, 실행하면 출력 파일을 `outputs/` 에 저장합니다. `check_hw03.py` 가 출력 파일을 읽으므로 파일 이름과 형식을 지킵니다.

| 단계 | 만들 파일 | 다음 단계가 쓰는 함수 | 읽는 것 | 저장하는 것 |
|---|---|---|---|---|
| 1 API 키 발급과 확인 | `step1_key.py` | `tmdb_get(path, params)`: TMDB 응답 | `.env` 의 TMDB 키 | `outputs/genres.json` |
| 2 수집 | `step2_collect.py` | `collect_movies()`: 영화 딕셔너리 리스트 | `tmdb_get`, `outputs/genres.json` | `outputs/movies.json` |
| 3 Document 만들기 | `step3_documents.py` | `make_documents(movies)`: Document 리스트 | `outputs/movies.json` | `outputs/documents.json` |
| 4 임베딩과 적재 | `step4_store.py` | `get_store()`: LangChain 벡터 DB 객체 | `outputs/documents.json` | `outputs/store_info.json` |
| 5 의미 검색과 메타데이터 필터링 | `step5_search.py` | `search(query, k, filter)`: (Document, 유사도) 리스트 | `get_store` | `outputs/search_results.json` |
| 6 조건 뽑기와 추천 답 | `step6_answer.py` | `recommend(question)`: 추천 딕셔너리 | `search` | `outputs/answers.json` |
| 7 대화 화면 | `streamlit_app.py` | - | `recommend` | `outputs/chat_screen.png`(화면 캡처) |

출력 파일의 형식:

- **`genres.json`:** 장르 목록 API 가 돌려준 그대로입니다. `{"genres": [{"id": 장르 번호, "name": "장르 이름"}, ...]}`
- **영화 하나(`movies.json` 의 항목):** `{"id": 영화 번호, "title": "제목", "overview": "한국어 줄거리", "release_date": "2026-MM-DD", "genres": ["장르 이름", ...], "vote_average": 평점, "vote_count": 투표 수, "original_language": "원어 코드"}`. 다른 값(포스터 경로 등)이 더 있어도 됩니다
- **Document 하나:** `{"page_content": "제목과 줄거리", "metadata": {"id": ..., "title": ..., "release_date": ..., "release_month": 개봉 월(1~12 정수), "genres": ..., "vote_average": ..., "vote_count": ..., "original_language": ...}}`. `genres` 를 리스트로 둘지 글로 둘지는 4단계에서 고를 벡터 DB 가 받는 값과 필터 연산자를 보고 3단계에서 정합니다
- **`documents.json`:** Document 리스트. 영화 하나가 Document 하나입니다
- **`store_info.json`:** `{"db": "chroma" 또는 "pgvector", "name": "컬렉션이나 테이블 이름", "count": 적재한 영화 수, "embedding_model": "임베딩 모델 이름"}`
- **`search_results.json`:** 질문마다 `{"mission": "A", "B" 또는 "C", "question": "질문", "filter": {걸었던 조건}, "results": [필터 없이 찾은 결과, ...], "filtered_results": [필터를 걸어 찾은 결과, ...]}`. 결과 하나는 Document 에 `"similarity": 코사인 유사도` 를 더한 딕셔너리입니다. 미션 A 는 `filter` 를 `{}`, `filtered_results` 를 `[]` 로 둡니다. `filter` 는 벡터 DB 에 넘긴 조건을 그대로 적습니다
- **`answers.json`:** 질문마다 `{"question": "대화 질문", "query": "뽑은 검색어", "filter": {뽑은 조건으로 만든 필터}, "movies": [검색 결과, ...], "answer": "추천 답 글"}`. 조건이 없는 질문은 `filter` 가 `{}` 입니다

## 05. 준비

① `uv run 업데이트.py` 로 받은 `내작업/day08_RAG_문서구조화_벡터검색/day08_hw_03_movie_vibe` 폴더를 VS Code 의 **File > Open Folder** 로 엽니다. Codex 는 연 폴더의 `AGENTS.md` 를 읽습니다.

② Codex 모델 버튼이 `GPT-6 Luna High`, 권한 버튼이 **Full access** 인지 봅니다([3일차 함께 따라 하기 실습](/docs/day03-practice) 01절).

③ Upstage 키는 8일차 폴더의 `.env` 를 그대로 씁니다. 1단계에서 받을 TMDB 키도 같은 `.env` 에 한 줄 더합니다. 이 폴더에는 `.env` 를 만들지 않습니다.

④ Context7 MCP 가 Codex 에 연결되어 있는지 새 채팅에서 `/mcp` 로 봅니다. 연결되어 있지 않으면 `day08_hw_00_vibe_rag/README.md` 04절 ④를 따릅니다.

⑤ 새 채팅에서 `AGENTS.md` 의 규칙을 알고 있는지 물어 확인합니다.

## 06. 1단계 API 키 발급과 확인

**목표:** TMDB 에 가입해 내 API 키를 받고, 8일차 폴더의 `.env` 에 적은 뒤 아주 작은 호출(영화 장르 목록 한 번)로 키가 동작하는지 확인합니다. 가입과 키 발급은 에이전트의 안내를 받아 내가 브라우저에서 직접 하고, 받은 키는 내가 직접 `.env` 에 적습니다. 키를 채팅에 붙여 넣지 않습니다.

**에이전트에게 물어볼 것**
- TMDB 에서 키를 받는 절차와 공식 문서의 근거
- TMDB 가 받는 인증 방식 가운데 이 과제에 맞는 것과 그 이유, 근거
- 키를 어디에 두고 코드에서 어떻게 읽어야 코드, 출력, GitHub 에 남지 않는지

**내 선택 기록**
- 에이전트 추천(방법, 이유, 근거):
- 내 의견(동의하는 점, 다르게 보는 점, 내 목적이나 제약):
- 최종 결정과 이유:

**완료 기준**
- `uv run python step1_key.py` 가 키가 있는지(값은 찍지 않음), 응답 상태 코드 200, 받은 장르 목록을 출력하고 `outputs/genres.json` 을 저장합니다
- 장르 이름이 한국어로 나옵니다
- `uv run python check_hw03.py 1` 이 "통과"를 출력합니다(이 폴더의 파일에 키처럼 보이는 글이 없는지도 봅니다)

<details>
<summary>힌트</summary>

- 근거로 볼 것: TMDB 공식 문서(Getting Started, Authentication), 노트북 준비 셀의 `.env` 읽기
- 공식 문서는 계정 설정 쪽의 API 링크에서 키를 신청하고, 키를 받기 전에 이용 약관에 동의하라고 안내했습니다(2026-12-13 확인). 신청 화면은 휴대폰이 아니라 컴퓨터 브라우저에서 엽니다([TMDB Getting Started](https://developer.themoviedb.org/docs/getting-started))
  <img src="../images/d08-hw03-tmdb-getting-started.webp" width="640" alt="TMDB Getting Started 문서에서 계정 설정의 API 링크로 키를 신청하라는 문장과 신청 화면은 컴퓨터에서 열라는 문장">
- 인증은 주소 뒤에 붙이는 `api_key` 와 `Authorization` 헤더에 넣는 읽기 전용 토큰(API Read Access Token) 두 방식이 있고, 공식 문서는 두 방식의 권한이 같다고 적었습니다([TMDB Authentication](https://developer.themoviedb.org/docs/authentication-application))
  <img src="../images/d08-hw03-tmdb-auth.webp" width="640" alt="TMDB Authentication 문서에서 계정의 API 설정에 있는 API Read Access Token 을 Authorization 헤더로 보내는 방식이 기본이라는 문단">
- `.env` 의 줄 이름은 고른 방식에 맞게 정합니다(예: 읽기 전용 토큰이면 `TMDB_ACCESS_TOKEN=`, `api_key` 면 `TMDB_API_KEY=`). `.env` 는 GitHub 에 올라가지 않는 파일입니다
- 장르 목록은 `GET https://api.themoviedb.org/3/genre/movie/list` 이고, `language` 를 주지 않으면 영어 이름을 받습니다
  <img src="../images/d08-hw03-tmdb-genre.webp" width="640" alt="TMDB 영화 장르 목록 API 의 주소와 language 파라미터의 기본값 en">
- 데이터 API 호출은 LangChain 이 아니라 `requests` 로 보내는 HTTP 요청입니다. `requests` 는 저장소 환경에 이미 있습니다

</details>

## 07. 2단계 2026년 개봉 영화 수집

**목표:** 2026년에 개봉한 영화만 한국어 제목과 줄거리로 받아, 필요한 값만 꺼내 `outputs/movies.json` 에 저장합니다. 뒤 단계는 이 파일만 읽고 API 를 다시 호출하지 않습니다.

**에이전트에게 물어볼 것**
- 2026년 개봉 영화만 받으려면 어느 엔드포인트와 파라미터가 맞는지와 그 공식 문서 근거
- 몇 편을 받을지, 그러려면 몇 번 호출하는지
- 한국어 줄거리가 비어 있는 영화를 어떻게 할지
- 5단계 메타데이터 필터링에 쓸 값으로 무엇을 저장할지

**내 선택 기록**
- 에이전트 추천(방법, 이유, 근거):
- 내 의견(동의하는 점, 다르게 보는 점, 내 목적이나 제약):
- 최종 결정과 이유:

**완료 기준**
- `uv run python step2_collect.py` 가 받은 첫 영화를 그대로 출력하고, 모은 영화 수를 출력한 뒤 `outputs/movies.json` 을 저장합니다
- 모은 영화가 30편 이상이고, 개봉일이 모두 2026년이며, 줄거리가 모두 비어 있지 않습니다
- `uv run python check_hw03.py 2` 가 "통과"를 출력합니다

<details>
<summary>힌트</summary>

- 근거로 볼 것: TMDB discover 문서, 첫 쪽을 받은 그대로 본 출력(한 쪽의 영화 수, 줄거리가 빈 영화 수)
- 조건으로 영화를 고르는 API 는 `GET https://api.themoviedb.org/3/discover/movie` 입니다([TMDB Discover Movie](https://developer.themoviedb.org/reference/discover-movie)). `language` 의 기본값은 `en-US` 이고, 개봉일 범위는 `primary_release_date.gte`, `primary_release_date.lte` 로 겁니다
  <img src="../images/d08-hw03-tmdb-discover.webp" width="560" alt="TMDB discover/movie 문서의 파라미터 목록에서 language 의 기본값 en-US 와 primary_release_date.gte, primary_release_date.lte">
- 결과의 장르는 번호 리스트(`genre_ids`)로 옵니다. 1단계의 `outputs/genres.json` 을 이용해 장르 번호를 이름으로 바꿉니다
- 쪽(`page`)마다 한 번씩 호출합니다. 여러 쪽에 같은 영화가 다시 나올 수 있으니 영화 번호(`id`)가 겹치지 않는지 봅니다
- 한국어 번역이 없는 영화는 줄거리가 빈 글로 올 수 있습니다

</details>

## 08. 3단계 영화 Document 만들기

**목표:** 영화 하나를 LangChain Document 하나로 만들고 `outputs/documents.json` 에 저장합니다. 글(`page_content`)에는 제목과 줄거리를, `metadata` 에는 검색 결과에 보여 줄 값과 필터에 쓸 값을 담습니다. 영화 줄거리는 짧아 통째로 임베딩해도 입력 한도 안에 들고, 나누면 한 영화의 이야기가 갈라지므로 청크 나누기는 하지 않습니다.

**에이전트에게 물어볼 것**
- 글에 제목을 함께 넣을지, 줄거리만 넣을지와 그 이유
- 개봉 월, 장르, 평점을 `metadata` 에 어떤 값의 종류(정수, 실수, 글, 리스트)로 둘지. 4단계에서 고를 벡터 DB 가 그 값과 필터 연산자를 받는지 근거와 함께
- 줄거리 길이가 임베딩 모델의 입력 한도 안인지

**내 선택 기록**
- 에이전트 추천(방법, 이유, 근거):
- 내 의견(동의하는 점, 다르게 보는 점, 내 목적이나 제약):
- 최종 결정과 이유:

**완료 기준**
- `uv run python step3_documents.py` 가 첫 Document 를 그대로 출력하고 `outputs/documents.json` 을 저장합니다
- `uv run python check_hw03.py 3` 이 "통과"를 출력합니다

<details>
<summary>힌트</summary>

- 근거로 볼 것: `movies.json` 의 줄거리 글자 수(가장 짧은 것, 평균, 가장 긴 것), Context7 로 찾은 벡터 DB 의 metadata 와 필터 문서
- 노트북 03 기초 1-2(FAQ 하나를 청크 하나로 만들기)와 같은 방식입니다
- 개봉 월은 `release_date` 에서 꺼낸 정수(1~12)로 두면 `$gte`, `$lte` 같은 범위 조건을 걸 수 있습니다
- 한 영화에 장르가 여럿입니다. 리스트를 그대로 `metadata` 에 넣을 수 있는지, 넣었을 때 "이 장르가 들어 있다"는 조건을 어떤 연산자로 거는지는 벡터 DB 마다 다릅니다
- 장르가 하나도 없는 영화가 있는지도 봅니다

</details>

## 09. 4단계 임베딩과 적재

**목표:** 영화 Document 를 임베딩해 벡터 DB 에 적재하고, `get_store()` 로 다시 열어 쓸 수 있게 합니다.

**에이전트에게 물어볼 것**
- 임베딩 모델(Solar `solar-embedding-2`, 로컬 `hotchpotch/bekko-embedding-v1-a25m`) 가운데 이 과제에 맞는 것과 그 이유, 근거
- Chroma 와 Supabase pgvector 가운데 이 과제에 맞는 것과 그 이유, 근거(3단계에서 정한 `metadata` 값과 필터 연산자를 받는지 포함)
- 거리 기준을 무엇으로 정할지와 그 기준이 임베딩 모델의 정규화와 어떤 관계가 있는지
- 다시 실행해도 같은 영화가 두 번 들어가지 않게 하는 방법

**내 선택 기록**
- 에이전트 추천(방법, 이유, 근거):
- 내 의견(동의하는 점, 다르게 보는 점, 내 목적이나 제약):
- 최종 결정과 이유:

**완료 기준**
- `uv run python step4_store.py` 가 적재한 영화 수를 출력하고 `outputs/store_info.json` 을 저장합니다
- 한 번 더 실행해도 영화 수가 그대로입니다
- `uv run python check_hw03.py 4` 가 "통과"를 출력합니다

<details>
<summary>힌트</summary>

- 근거로 볼 것: 노트북 02, 03의 적재 결과, Context7 로 찾은 `Chroma` 또는 `PGVectorStore` 문서, 모델 카드
- 노트북 02(`day08_02_embedding_supabase.ipynb`)의 임베딩 모델 고르기, 노트북 03(`day08_03_store_search.ipynb`) 기초 1(적재), 기초 4(내 컴퓨터에 저장하는 벡터 DB Chroma)
- 라이브러리: `langchain_upstage` 의 `UpstageEmbeddings`, `langchain_huggingface` 의 `HuggingFaceEmbeddings`, `langchain_chroma` 의 `Chroma`, `langchain_postgres` 의 `PGVectorStore`
- TMDB 의 영화 번호(`id`)는 영화마다 다릅니다. Document 의 id 로 쓸 수 있는지 생각해 봅니다
- Supabase 를 쓰면 이 과제용 새 테이블을 만들고 8일차의 `chunks` 테이블은 그대로 둡니다. Chroma 는 `chroma_db/` 폴더에 저장합니다

</details>

## 10. 5단계 의미 검색과 메타데이터 필터링

**목표:** 질문과 가까운 영화를 찾는 `search(query, k, filter)` 를 만들고, 아래 질문을 검색해 `outputs/search_results.json` 에 저장합니다.

- 미션 A 1개 이상: 필터 없이 줄거리의 뜻으로 찾습니다. 질문에 줄거리의 낱말을 그대로 쓰지 않고 다른 말로 묻습니다
- 미션 B 2개 이상: 조건 하나(예: 장르, 개봉 월 범위의 한쪽, 평점 이상, 원어)를 걸어 찾고, 같은 질문을 필터 없이 찾은 결과와 함께 저장합니다
- 미션 C 2개 이상: 조건 두 개 이상을 `$and` 나 `$or` 로 묶어 찾고(예: 개봉 월 3~5월이면서 평점 7 이상), 필터 없이 찾은 결과와 함께 저장합니다

**에이전트에게 물어볼 것**
- 상위 k 를 몇으로 할지와 그 이유
- 내가 고른 벡터 DB 의 필터 문법: 같다, 이상과 이하, 목록 가운데 하나(`$in`), 리스트에 들어 있음, 여러 조건 묶기를 어떻게 쓰는지와 그 근거(설치 버전의 문서나 소스)
- 필터 결과가 모두 조건에 맞는지 코드로 어떻게 확인할지

**내 선택 기록**
- 에이전트 추천(방법, 이유, 근거):
- 내 의견(동의하는 점, 다르게 보는 점, 내 목적이나 제약):
- 최종 결정과 이유:

**완료 기준**
- `uv run python step5_search.py` 가 첫 검색 결과를 받은 그대로 출력하고, 질문마다 필터 없이 찾은 결과와 필터를 걸어 찾은 결과의 제목, 개봉일, 장르, 평점, 유사도를 출력한 뒤 `outputs/search_results.json` 을 저장합니다
- 필터를 걸어 찾은 결과가 모두 그 조건에 맞습니다
- `uv run python check_hw03.py 5` 가 "통과"를 출력합니다

<details>
<summary>힌트</summary>

- 근거로 볼 것: 필터 없이 찾은 결과와 필터를 걸어 찾은 결과(`check_hw03.py 5` 의 표), Context7 로 찾은 필터 문법 문서
- 노트북 03 기초 2(유사도 검색과 filter), 기초 4(Chroma 검색)
- 벡터 DB 객체의 `similarity_search_with_score` 에 `filter` 를 넘깁니다. 같다는 조건은 `{"original_language": "ko"}` 꼴이고, 범위나 목록 조건, 여러 조건 묶기는 벡터 DB 마다 문법과 지원하는 연산자가 다릅니다
- Chroma 는 `{"$and": [조건1, 조건2]}` 처럼 조건이 둘 이상이면 묶어야 하고, 묶을 때는 조건이 두 개 이상이어야 합니다. 빈 조건 `{}` 를 그대로 넘기지 않습니다
- Supabase(`PGVectorStore`)는 `metadata_columns` 로 테이블의 열로 둔 키는 열 값으로, 나머지 키는 `langchain_metadata` JSON 안의 값으로 비교합니다
- 필터를 걸었는데 결과가 0개면 그 조건에 맞는 영화가 실제로 있는지 `documents.json` 에서 먼저 셉니다

</details>

## 11. 6단계 질문에서 조건 뽑기와 추천 답

**목표:** 대화 질문 하나를 받아 LLM 구조화 출력으로 검색어와 필터 조건을 뽑고(미션 D), 5단계의 `search` 로 찾은 영화만 근거로 영화 제목이 붙은 추천 답을 만드는 `recommend(question)` 를 만듭니다(미션 E). 아래 기록 칸에 적은 질문 3개의 결과를 `outputs/answers.json` 에 저장합니다.

**에이전트에게 물어볼 것**
- 질문에서 뽑을 조건의 스키마(검색어, 장르, 개봉 월 범위, 평점 하한, 원어 등)와 값의 종류. 장르 이름은 어떻게 `genres.json` 의 이름과 맞출지
- 뽑은 조건을 5단계의 필터 문법으로 바꾸는 방법(조건이 없을 때, 하나일 때, 여럿일 때)
- "봄", "여름 개봉작" 같은 말을 개봉 월 범위로 바꾸는 규칙을 시스템 프롬프트와 코드 가운데 어디에 둘지
- 추천 답이 근거에 없는 영화를 지어내지 않게 하는 시스템 프롬프트 규칙

**내 선택 기록**
- 대화 화면에서 물어볼 질문 3개(둘 이상은 조건이 든 질문):
- 에이전트 추천(방법, 이유, 근거):
- 내 의견(동의하는 점, 다르게 보는 점, 내 목적이나 제약):
- 최종 결정과 이유:

**완료 기준**
- `uv run python step6_answer.py` 가 첫 질문에서 뽑은 조건을 받은 그대로 출력하고, 질문마다 검색어, 필터, 찾은 영화, 추천 답을 출력한 뒤 `outputs/answers.json` 을 저장합니다
- 질문이 3개 이상이고, 그 가운데 2개 이상의 질문에 필터가 걸리며, 찾은 영화가 모두 필터 조건에 맞습니다
- 추천 답에 찾은 영화의 제목이 들어 있습니다
- `uv run python check_hw03.py 6` 이 "통과"를 출력합니다

<details>
<summary>힌트</summary>

- 근거로 볼 것: 6일차 노트북 02의 구조화 출력, 노트북 03의 근거가 붙은 답, 질문 3개에서 뽑힌 조건을 받은 그대로 본 출력
- 6일차 노트북 02(`day06_02_structured.ipynb`)의 `BaseModel`, `Field`, `with_structured_output`
- 노트북 03(`day08_03_store_search.ipynb`) 응용 5(질문에서 검색어와 필터 조건 뽑기)
- 질문에 없는 조건은 비워 두게 스키마 필드에 기본값 `None` 을 둡니다
- 장르 이름이 `genres.json` 의 이름과 한 글자라도 다르면 필터 결과가 0개가 됩니다
- 라이브러리: `langchain_upstage` 의 `ChatUpstage`(`solar-mini-4-5`), `langchain_core` 의 `ChatPromptTemplate`

</details>

## 12. 7단계 Streamlit 대화 화면

**목표:** 대화 UI 하나로 된 영화 검색 화면을 만듭니다. 질문을 입력하면 사용자 말풍선과 답 말풍선이 번갈아 쌓이고, 답 말풍선에는 추천 답, 뽑은 검색어와 필터 조건(작게), 찾은 영화 카드(제목, 개봉일, 장르, 평점, 유사도, 줄거리 앞부분)가 보입니다. 화면에 둘 것은 아래와 같습니다.

- 페이지 제목과 아이콘, 첫 화면의 안내 말풍선과 예시 질문 몇 개
- `st.chat_input` 으로 질문 받기, `st.chat_message` 로 말풍선 보이기, 대화 기록은 `st.session_state` 에 두기
- 답을 만드는 동안 `st.spinner`, 찾은 영화가 없을 때의 안내
- 화면 아래 데이터 출처 한 줄(`data/SOURCE.md` 의 문구)
- Streamlit 기본 기능만 씁니다(외부 CSS 프레임워크 없이). 사이드바 필터, 필터 켜고 끄기 칸은 두지 않습니다. 조건은 질문에서 뽑습니다

**에이전트에게 물어볼 것**
- 대화 기록을 어떻게 유지할지(화면이 다시 그려질 때 지난 말풍선이 사라지지 않게)
- 질문에서 조건을 뽑아 찾는 함수와 화면 코드를 어떻게 나눌지, 그 이유
- 벡터 DB 와 모델을 질문마다 새로 만들지 않으려면 어떻게 할지
- 영화 결과를 보기 좋게 보여 주려면 어떤 기본 위젯이 맞는지

**내 선택 기록**
- 에이전트 추천(방법, 이유, 근거):
- 내 의견(동의하는 점, 다르게 보는 점, 내 목적이나 제약):
- 최종 결정과 이유:

**완료 기준**
- 이 폴더에서 `uv run python -m streamlit run streamlit_app.py` 로 화면이 뜹니다
- 질문 3개를 대화로 넣어 추천 답, 뽑힌 조건, 영화 카드가 보이고, 조건이 있는 질문은 카드의 장르, 개봉일, 평점이 모두 조건에 맞는지 화면에서 확인합니다
- 대화가 쌓인 화면을 캡처해 `outputs/chat_screen.png` 로 저장합니다
- `uv run python check_hw03.py 7` 이 "통과"를 출력합니다

<details>
<summary>힌트</summary>

- 근거로 볼 것: 8일차 `app/README.md` 의 층 구조와 `st.cache_resource`, Context7 로 찾은 Streamlit 대화 화면 문서
- 8일차 `app/README.md` 의 층 구조: 화면 코드는 서비스 함수를 호출하기만 합니다. 여기서는 `streamlit_app.py` 가 `step6_answer.py` 의 `recommend` 만 호출하고, 검색과 필터 로직을 화면 코드에 넣지 않습니다
- 8일차 `app/presentation/streamlit_app.py` 의 `@st.cache_resource` 를 붙인 함수는 앱이 켜져 있는 동안 결과를 한 번만 만들고 다시 씁니다
- Streamlit 은 위젯을 누르거나 입력할 때마다 파일을 위에서 아래로 다시 실행합니다. 그래서 지난 대화는 `st.session_state` 에 담아 두고 매번 다시 그립니다
- `python -m streamlit` 으로 실행해야 이 폴더의 파이썬 환경과 파일 경로를 그대로 씁니다

</details>

## 13. 선택 미션 F 비교

**목표:** 같은 질문 3개로 두 벡터 DB(Chroma 와 Supabase pgvector) 또는 두 임베딩 모델(Solar 와 bekko)의 결과를 비교합니다. 비교할 것과 방법을 Codex 에 묻고, 결과를 아래 비교 기록에 적습니다. 비교에 쓴 파일도 commit 합니다.

**비교 기록**
- 비교한 것:
- 질문과 두 결과의 상위 3편:
- 다른 점과 그 까닭:

<details>
<summary>힌트</summary>

- 임베딩 모델을 바꾸면 영화를 모두 다시 임베딩해 다른 컬렉션이나 테이블에 넣습니다. 앞 단계의 `outputs/` 파일은 그대로 둡니다
- 두 벡터 DB 를 비교하면 필터 문법의 차이(리스트 값, 연산자)도 함께 적습니다

</details>

## 14. 8단계 전체 확인

**목표:** 전체 결과를 보고, 결과가 왜 그렇게 나왔는지 해석해 아래 평가 기록에 적습니다.

**할 일**
- `uv run python check_hw03.py` 로 1~7단계를 한 번에 확인합니다
- 뜻에 맞지 않는 영화가 나온 질문이나 조건을 잘못 뽑은 질문은 어느 단계의 결정 때문인지 근거와 함께 적습니다. 검색 결과가 기대와 달라도 통과입니다

**평가 기록**
- 미션 A 에서 질문의 뜻에 맞는 영화가 나온 질문과 그렇지 않은 질문:
- 필터를 걸었을 때 결과가 달라진 점(미션 B, C):
- 질문에서 조건을 잘못 뽑은 예와 그 까닭(미션 D):
- 다시 한다면 바꿀 단계와 방법:

**완료 기준**
- `uv run python check_hw03.py` 가 1~8단계를 모두 "통과"로 출력합니다. 8단계는 이 README 의 내 선택 기록과 평가 기록에 빈 칸이 없는지 봅니다

<details>
<summary>힌트</summary>

- 미션 A 에서 뜻이 가까운 영화가 나왔는지, 질문의 낱말이 줄거리에 그대로 있었던 영화만 나왔는지 봅니다
- 필터를 걸었을 때 순위가 어떻게 바뀌었는지, 조건에 맞는 영화가 적어 결과가 k 편보다 적게 나온 질문이 있는지 봅니다

</details>

## 15. 제출

제출은 8일차 폴더 `README.md` 의 **제출할 내용**과 **제출 전 확인**을 따릅니다([8일차 과제형 실습](/docs/day08-materials) 08절). push 한 뒤 GitHub 의 `day08_RAG_문서구조화_벡터검색/day08_hw_03_movie_vibe` 폴더에서 아래를 확인합니다.

- 단계 파일 일곱 개: `step1_key.py` ~ `step6_answer.py`, `streamlit_app.py`
- `outputs/` 의 파일 일곱 개: `genres.json`, `movies.json`, `documents.json`, `store_info.json`, `search_results.json`, `answers.json`, `chat_screen.png`
- 내 선택 기록과 평가 기록을 채운 이 `README.md`
- 1~8단계의 commit 기록
