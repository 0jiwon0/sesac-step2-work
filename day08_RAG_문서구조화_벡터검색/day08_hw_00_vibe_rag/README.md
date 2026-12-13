# 8일차 과제 HW00 바이브코딩 RAG

보건복지부 「2026 나에게 힘이 되는 복지서비스(청년층)」의 고용지원, 주거지원 23쪽으로, 질문하면 쪽 번호가 붙은 답을 주는 작은 RAG 를 바이브코딩으로 만듭니다. 오늘 노트북에서 한 여섯 단계를 Codex 와 함께 파이썬 파일로 하나씩 만들고, 단계마다 이 문서에 맞는 기법을 근거를 갖고 내가 정합니다. 막히면 강사에게 질문합니다.

## 01. 요구사항

- **대상 사용자:** 취업을 준비하며 받을 수 있는 고용, 주거 지원을 찾는 20~30대 청년
- **해결할 문제:** 청년 복지서비스 안내서는 길고 표가 많아 내게 맞는 지원 내용과 금액을 바로 찾기 어렵습니다
- **핵심 기능:** 안내서에 관해 물으면 표와 글에서 근거 청크를 찾아 그 청크만으로 답하고, 답에 근거의 쪽 번호를 붙입니다
- **완료 기준:** 평가 문항 5개를 검색해 쪽 번호가 붙은 답을 받고, `check_hw00.py` 가 1~7단계를 모두 "통과"로 출력합니다

## 02. 단계마다 하는 일

1~6단계는 모두 아래 순서로 진행합니다. 단계마다 파이썬 파일 하나가 생기고, 다음 단계는 앞 단계의 함수나 출력 파일을 이어 씁니다. 단계가 바뀌면 새 채팅을 엽니다.

1. **유도 질문:** 그 단계의 "에이전트에게 물어볼 것"을 내 말로 묻습니다
2. **추천과 근거:** 받은 추천의 근거가 실제로 확인한 것(이 문서에서 본 사실, 작은 비교 실험, 공식 문서와 노트북 결과)인지 봅니다. "보통 이렇게 한다"는 근거가 아닙니다
3. **내 의견:** 동의하는 점, 다르게 보는 점, 내 목적이나 제약(비용, 속도, 내 컴퓨터 사양)을 정리합니다
4. **최종 결정:** 쓸 기법을 내가 정합니다. 추천과 달라도 됩니다. 2~4를 그 단계의 **내 선택 기록** 칸에 적습니다
5. **구현 계획:** 만들 파일과 함수, 입력과 출력, 확인 방법을 먼저 받아 읽고 승인합니다(계획 모드 `/plan` 도 됩니다)
6. **구현과 확인:** 내가 터미널에서 실행해 완료 기준을 확인합니다. 기대와 다르면 지금 결과, 기대한 결과, 고칠 곳을 적어 다시 요청합니다
7. **commit:** 이 폴더의 터미널에서 `git status` 로 올라갈 파일을 보고 commit 합니다. `.env` 로 시작하는 파일이 보이면 멈추고 강사에게 알립니다. 메시지는 무엇을 왜 했는지 한 문장으로 씁니다(예: `1단계 문서 파싱: 표 쪽 비교 결과로 Document Parse 를 골라 elements.json 저장`)

기록 칸은 칸 이름 뒤에 적고, 길면 다음 줄에 들여 써도 됩니다. 근거에는 무엇을 확인했는지와 그 결과(숫자, 출력, 문서 링크)를 적습니다.

## 03. 파일과 약속

| 파일 | 하는 일 |
|---|---|
| `AGENTS.md` | Codex 가 이 폴더에서 지킬 규칙(선택지와 근거를 먼저 보이고 내 결정 기다리기, LangChain 으로 만들기, Context7 로 최신 문서 찾기, 아래 약속 지키기) |
| `check_hw00.py` | `outputs/` 의 파일과 이 README 의 기록 칸으로 단계마다 확인합니다. 고치지 않습니다 |
| `data/youth_welfare_2026.pdf` | 문서(안내서의 고용지원, 주거지원 부분 발췌). 출처는 `data/SOURCE.md` |
| `data/pages.json` | 발췌 PDF 의 쪽과 원본 쪽 번호의 대응 |
| `data/sections.json` | 절 이름(고용지원, 주거지원, 주거대출)과 그 절의 원본 쪽 범위 |
| `data/checks.json` | 평가 문항 5개(질문, 정답 낱말, 정답 쪽). 문항 1~4는 표에서, 문항 5는 글에서 읽습니다 |

단계 파일은 이 폴더에 만들고, 실행하면 출력 파일을 `outputs/` 에 저장합니다. `check_hw00.py` 가 출력 파일을 읽으므로 파일 이름과 형식을 지킵니다.

| 단계 | 만들 파일 | 다음 단계가 쓰는 함수 | 읽는 것 | 저장하는 것 |
|---|---|---|---|---|
| 1 문서 파싱 | `step1_parse.py` | `parse_pdf(path)`: Document 리스트 | `data/youth_welfare_2026.pdf`, `data/pages.json`, `data/sections.json` | `outputs/elements.json` |
| 2 청크 나누기 | `step2_chunk.py` | `make_chunks(elements)`: Document 리스트 | `outputs/elements.json` | `outputs/chunks.json` |
| 3 임베딩 | `step3_embed.py` | `get_embeddings()`: LangChain 임베딩 객체 | - | `outputs/embedding_check.json` |
| 4 적재 | `step4_store.py` | `get_store()`: LangChain 벡터 DB 객체 | `outputs/chunks.json`, `get_embeddings` | `outputs/store_info.json` |
| 5 검색 | `step5_search.py` | `search(question, k, filter)`: Document 리스트 | `get_store`, `data/checks.json` | `outputs/search_results.json` |
| 6 근거가 붙은 답 | `step6_answer.py` | `answer(question)`: 답 딕셔너리 | `search`, `data/checks.json` | `outputs/answers.json` |

출력 파일의 형식:

- **Document 하나:** `{"page_content": "글", "metadata": {"page": 26, "section": "고용지원", ...}}`. `page` 는 원본 쪽 번호이고, 로더가 매긴 발췌 PDF 의 쪽 번호를 `data/pages.json` 으로 바꿔 넣습니다. `section` 은 그 쪽이 포함된 절 이름이고 `data/sections.json` 의 쪽 범위로 정합니다(1단계에서 붙이고 2단계 청크까지 이어 갑니다). `metadata` 에 다른 값(요소 종류 `category` 등)이 더 있어도 됩니다
- **`elements.json`, `chunks.json`:** Document 리스트
- **`embedding_check.json`:** `{"model": "모델 이름", "dim": 벡터 차원 수}`
- **`store_info.json`:** `{"db": "chroma" 또는 "pgvector", "name": "컬렉션이나 테이블 이름", "count": 적재한 청크 수}`
- **`search_results.json`:** 평가 문항마다 `{"question": "질문", "results": [필터 없이 찾은 Document, ...], "filter": {걸었던 조건}, "filtered_results": [필터를 걸어 찾은 Document, ...]}`. `filter` 는 벡터 DB 에 넘긴 조건을 그대로 적습니다(예: `{"section": "고용지원"}`)
- **`answers.json`:** 평가 문항마다 `{"question": "질문", "answer": "답 글", "pages": [근거로 쓴 원본 쪽 번호]}`
- `search_results.json` 과 `answers.json` 의 질문은 `data/checks.json` 의 질문을 그대로 씁니다

## 04. 준비

① `uv run 업데이트.py` 로 받은 `내작업/day08_RAG_문서구조화_벡터검색/day08_hw_00_vibe_rag` 폴더를 VS Code 의 **File > Open Folder** 로 엽니다. Codex 는 연 폴더의 `AGENTS.md` 를 읽습니다.

② Codex 모델 버튼이 `GPT-6 Luna High`, 권한 버튼이 **Full access** 인지 봅니다([3일차 함께 따라 하기 실습](/docs/day03-practice) 01절).

③ 키와 DB 접속 주소는 8일차 폴더의 `.env` 를 그대로 씁니다. 이 폴더에는 `.env` 를 만들지 않습니다.

④ 강사와 함께 Context7 MCP 를 Codex 에 연결합니다. Context7 은 라이브러리의 최신 공식 문서를 찾아 Codex 에 넣어 주는 MCP 이고, `AGENTS.md` 는 LangChain 코드를 쓰기 전에 Context7 로 문서를 찾게 합니다.

- [context7.com/dashboard](https://context7.com/dashboard?tab=settings) 에 가입하고 API 키를 받습니다(무료 플랜은 한 달에 1,000번 호출이었습니다. 2026-12-13 확인)
- [3일차 함께 따라 하기 실습](/docs/day03-practice) 06절 ②와 같은 방법으로 `config.toml` 을 열고, 맨 아래에 빈 줄을 하나 둔 뒤 아래 네 줄을 넣고 `YOUR_API_KEY` 를 받은 키로 바꿉니다
- VS Code 를 완전히 닫았다가 다시 열고, 새 채팅에서 `/mcp` 를 입력해 목록에 `context7` 이 보이는지 봅니다

```toml 설정 파일 (~/.codex/config.toml)
[mcp_servers.context7]
command = "npx"
args = ["-y", "@upstash/context7-mcp", "--api-key", "YOUR_API_KEY"]
startup_timeout_sec = 20
```

<details>
<summary>힌트</summary>

- 시작할 때 시간 초과 오류가 나면 `startup_timeout_sec` 을 `40` 으로 늘립니다
- Windows 에서 목록에 `context7` 이 없으면 `command`, `args` 두 줄을 `command = "cmd"`, `args = ["/c", "npx", "-y", "@upstash/context7-mcp", "--api-key", "YOUR_API_KEY"]` 로 바꾸고 VS Code 를 다시 엽니다. [3일차 함께 따라 하기 실습](/docs/day03-practice) 06절의 Playwright MCP 와 같은 방법입니다
- 설정은 Context7 공식 문서([MCP Clients](https://context7.com/docs/resources/all-clients) 의 OpenAI Codex, [upstash/context7](https://github.com/upstash/context7), [Plans & Pricing](https://context7.com/docs/plans-pricing))에서 2026-12-13 에 확인했습니다
- `config.toml` 은 내 컴퓨터의 Codex 설정 파일이라 GitHub 에 올라가지 않습니다

</details>

⑤ 새 채팅에서 `AGENTS.md` 의 규칙을 알고 있는지 물어 확인합니다.

## 05. 1단계 문서 파싱

**목표:** PDF 에서 글과 표를 읽어 원본 쪽 번호(`page`)와 절 이름(`section`)을 붙인 Document 리스트로 만들고 `outputs/elements.json` 에 저장합니다.

**에이전트에게 물어볼 것**
- 이 PDF 에서 표가 있는 쪽은 어디이고, 글자만 뽑으면 표의 어떤 정보가 사라지는지
- `PyPDFLoader` 와 Document Parse(`UpstageDocumentParseLoader`) 가운데 이 문서에 맞는 것과 그 이유, 근거
- 쪽 단위와 요소 단위 가운데 어느 단위로 받을지

**내 선택 기록**
- 에이전트 추천(기법, 이유, 근거):
- 내 의견(동의하는 점, 다르게 보는 점, 내 목적이나 제약):
- 최종 결정과 이유:

**완료 기준**
- `uv run python step1_parse.py` 가 첫 항목을 받은 그대로 출력하고 `outputs/elements.json` 을 저장합니다
- `uv run python check_hw00.py 1` 이 "통과"를 출력합니다

<details>
<summary>힌트</summary>

- 근거로 볼 것: 두 방식으로 표가 있는 쪽 하나를 뽑아 나란히 비교한 출력
- 노트북 01(`day08_01_parse_chunk.ipynb`) 기초 1의 글자만 뽑기와 Document Parse 비교, 응용 1
- 라이브러리: `langchain_community` 의 `PyPDFLoader`, `langchain_upstage` 의 `UpstageDocumentParseLoader`
- 로더가 매기는 쪽 번호가 0부터인지 1부터인지 확인한 뒤 `data/pages.json` 으로 원본 쪽 번호로 바꿉니다
- 표가 많은 쪽은 원본 21, 26, 29쪽입니다
- `UpstageDocumentParseLoader` 는 `coordinates` 의 기본값이 `True` 라 요소의 좌표(`x`, `y` 를 담은 딕셔너리의 리스트)를 `metadata` 에 넣습니다. Chroma 는 `metadata` 의 리스트 값에 글, 숫자, 참거짓만 받으므로 좌표가 있으면 적재할 때 오류가 납니다. 좌표가 필요 없으면 노트북 01 기초 1처럼 `coordinates=False` 로 끕니다

</details>

## 06. 2단계 청크 나누기

**목표:** 1단계 결과를 청크로 나눠 `outputs/chunks.json` 에 저장합니다.

**에이전트에게 물어볼 것**
- 고정 길이, 재귀적 나누기, 요소 단위 등 가운데 이 문서에 맞는 방식과 그 이유, 근거
- 길이로 나눈다면 청크 크기와 겹침을 얼마로 할지, 왜 그 값인지
- 표 하나가 두 청크로 갈라지지 않게 할 수 있는지

**내 선택 기록**
- 에이전트 추천(기법, 이유, 근거):
- 내 의견(동의하는 점, 다르게 보는 점, 내 목적이나 제약):
- 최종 결정과 이유:

**완료 기준**
- `uv run python step2_chunk.py` 가 `outputs/elements.json` 을 읽어 첫 청크를 출력하고 `outputs/chunks.json` 을 저장합니다
- `uv run python check_hw00.py 2` 가 "통과"를 출력하고, 문항마다 정답 청크 수가 1 이상입니다

<details>
<summary>힌트</summary>

- 근거로 볼 것: 두 방식으로 나눈 청크 수와 글자 수, 정답 낱말이 든 청크(`check_hw00.py 2` 의 표)
- 노트북 01 기초 2(청크 나누기), 응용 2(요소 단위 청크)
- 라이브러리: `langchain_text_splitters` 의 `RecursiveCharacterTextSplitter`. 요소 단위는 요소 하나를 청크 하나로 씁니다
- 정답 청크 수가 0인 문항이 있으면 그 문항의 정답 쪽 청크를 열어 정답 낱말이 어디로 갔는지 봅니다

</details>

## 07. 3단계 임베딩

**목표:** 청크와 질문을 벡터로 바꿀 임베딩 모델을 정하고, `get_embeddings()` 로 만들어 씁니다.

**에이전트에게 물어볼 것**
- Solar(`solar-embedding-2`)와 로컬 임베딩 모델(`hotchpotch/bekko-embedding-v1-a25m`) 가운데 이 과제에 맞는 것과 그 이유, 근거
- 질문용과 문서용을 나눠 임베딩하는지, 돌려받는 벡터가 정규화되어 있는지(길이 1)
- 고른 모델의 벡터 차원과 최대 입력 길이가 이 문서의 청크에 맞는지

**내 선택 기록**
- 에이전트 추천(기법, 이유, 근거):
- 내 의견(동의하는 점, 다르게 보는 점, 내 목적이나 제약):
- 최종 결정과 이유:

**완료 기준**
- `uv run python step3_embed.py` 가 질문 하나의 벡터 앞부분과 차원, 벡터 길이를 출력하고 `outputs/embedding_check.json` 을 저장합니다
- `uv run python check_hw00.py 3` 이 "통과"를 출력합니다

<details>
<summary>힌트</summary>

- 근거로 볼 것: 모델 카드, MTEB 한국어 점수, 노트북 02의 결과, 평가 문항 질문 하나와 정답 청크의 코사인 유사도
- 노트북 01 기초 3(벡터와 임베딩), 노트북 02(`day08_02_embedding_supabase.ipynb`)의 로컬 임베딩과 MTEB 보는 법
- 라이브러리: `langchain_upstage` 의 `UpstageEmbeddings`, `langchain_huggingface` 의 `HuggingFaceEmbeddings`
- 모델을 바꾸면 청크를 모두 다시 임베딩해야 합니다. 4단계를 시작하기 전에 정합니다

</details>

## 08. 4단계 적재

**목표:** 청크를 임베딩해 벡터 DB 에 적재하고, `get_store()` 로 다시 열어 쓸 수 있게 합니다.

**에이전트에게 물어볼 것**
- Chroma 와 Supabase pgvector 가운데 이 과제에 맞는 것과 그 이유, 근거
- 거리 기준(코사인, 유클리드, 내적)을 무엇으로 정할지와 3단계 모델의 정규화와의 관계
- 다시 실행해도 같은 청크가 두 번 들어가지 않게 하는 방법
- 5단계에서 거를 `metadata`(`section`, `page`)를 어떻게 저장할지(Supabase 는 테이블의 열로 둘지)

**내 선택 기록**
- 에이전트 추천(기법, 이유, 근거):
- 내 의견(동의하는 점, 다르게 보는 점, 내 목적이나 제약):
- 최종 결정과 이유:

**완료 기준**
- `uv run python step4_store.py` 가 적재한 청크 수를 출력하고 `outputs/store_info.json` 을 저장합니다
- 한 번 더 실행해도 청크 수가 그대로입니다
- `uv run python check_hw00.py 4` 가 "통과"를 출력합니다

<details>
<summary>힌트</summary>

- 근거로 볼 것: 노트북 02, 03의 적재 결과, Context7 로 찾은 `Chroma` 또는 `PGVectorStore` 문서
- 노트북 02의 Supabase 테이블 만들기와 조회, 노트북 03(`day08_03_store_search.ipynb`) 기초 1(적재), 기초 4(내 컴퓨터에 저장하는 벡터 DB Chroma)
- 라이브러리: `langchain_chroma` 의 `Chroma`, `langchain_postgres` 의 `PGVectorStore`
- Supabase 를 쓰면 이 과제용 새 테이블을 만들고 8일차의 `chunks` 테이블은 그대로 둡니다. Chroma 는 `chroma_db/` 폴더에 저장합니다

</details>

## 09. 5단계 검색과 메타데이터 필터링

**목표:** 질문과 가까운 청크를 찾는 `search(question, k, filter)` 를 만들고, 평가 문항 5개의 질문마다 필터 없이 한 번, 메타데이터 필터를 걸어 한 번 검색해 `outputs/search_results.json` 에 함께 저장합니다. 메타데이터 필터링은 청크의 `metadata` 값(`section`, `page` 등)에 조건을 걸어 그 조건에 맞는 청크 안에서만 찾는 것입니다. 앱에서 사용자가 분야(고용지원, 주거지원, 주거대출)를 골라 묻는 상황으로 생각합니다.

**에이전트에게 물어볼 것**
- 상위 k 를 몇으로 할지와 그 이유, 근거
- 이 문서에서 어떤 `metadata` 로 좁히면 검색이 나아지는지, 그 근거
- Chroma 와 Supabase pgvector 는 필터 문법과 거를 수 있는 키가 어떻게 다른지(조건 여러 개를 함께 거는 법 포함)

**내 선택 기록**
- 에이전트 추천(기법, 이유, 근거):
- 내 의견(동의하는 점, 다르게 보는 점, 내 목적이나 제약):
- 최종 결정과 이유:

**완료 기준**
- `uv run python step5_search.py` 가 평가 문항마다 필터 없이 찾은 결과와 필터를 걸어 찾은 결과의 쪽, `section`, 유사도를 출력하고 `outputs/search_results.json` 을 저장합니다
- 필터를 걸어 찾은 결과가 모두 그 조건에 맞습니다
- `uv run python check_hw00.py 5` 가 "통과"를 출력합니다

<details>
<summary>힌트</summary>

- 근거로 볼 것: 필터 없이와 필터를 걸었을 때의 정답 청크 순위(`check_hw00.py 5` 의 표), k 를 바꿔 본 결과, Context7 로 찾은 필터 문법 문서, 노트북 03의 정답 청크 순위 점검
- 노트북 03 기초 2(유사도 검색), 응용 2(정답 청크 순위 점검)
- 벡터 DB 객체의 `similarity_search_with_score` 에 `filter` 를 넘깁니다. 같다는 조건은 `{"section": "고용지원"}` 꼴이고, 범위나 목록 조건(`$gte`, `$in` 등)과 여러 조건을 함께 거는 법은 벡터 DB 마다 다르니 Context7 로 확인합니다
- Chroma 는 `metadata` 에 넣은 키로 바로 거릅니다. Supabase(`PGVectorStore`)는 `metadata_columns` 로 테이블의 열로 둔 키는 열 값으로 비교해 빠르고 색인을 걸 수 있고, 나머지 키는 `langchain_metadata` JSON 안의 값으로 비교합니다
- 정답 청크 순위가 "없음"인 문항은 1~4단계 가운데 어디서 정답이 빠졌는지 거꾸로 따라가 봅니다

</details>

## 10. 6단계 근거가 붙은 답

**목표:** 검색한 청크만 근거로 답하고 근거의 원본 쪽 번호를 붙이는 `answer(question)` 를 만들고, 평가 문항 5개의 답을 `outputs/answers.json` 에 저장합니다.

**에이전트에게 물어볼 것**
- 근거 청크를 모델에 어떤 형식으로 넘기고, 근거 번호와 쪽을 답에 어떻게 붙일지
- 근거에 답이 없을 때 어떻게 답하게 할지
- 시스템 프롬프트에 넣을 규칙과 그 이유

**내 선택 기록**
- 에이전트 추천(기법, 이유, 근거):
- 내 의견(동의하는 점, 다르게 보는 점, 내 목적이나 제약):
- 최종 결정과 이유:

**완료 기준**
- `uv run python step6_answer.py` 가 평가 문항마다 답과 쪽 번호를 출력하고 `outputs/answers.json` 을 저장합니다
- 문서에 없는 질문 하나에도 지어낸 답이 아니라 근거에 없다는 답이 나옵니다
- `uv run python check_hw00.py 6` 이 "통과"를 출력합니다

<details>
<summary>힌트</summary>

- 근거로 볼 것: 노트북 03의 근거가 붙은 답, 문서에 없는 질문 하나를 넣어 본 답
- 노트북 03 기초 3(검색 결과로 답하기), 응용 3(쪽 번호가 붙은 답)
- 라이브러리: `langchain_upstage` 의 `ChatUpstage`(`solar-mini-4-5`), `langchain_core` 의 `ChatPromptTemplate`
- 답에 붙은 쪽을 PDF 에서 열어 답이 정말 그 쪽에 있는지 눈으로 확인합니다

</details>

## 11. 7단계 평가

**목표:** 평가 문항 5개로 전체 결과를 보고, 결과가 왜 그렇게 나왔는지 해석해 아래 평가 기록에 적습니다.

**할 일**
- `uv run python check_hw00.py` 로 1~6단계를 한 번에 확인합니다
- 정답 청크 순위가 낮거나 "없음"인 문항은 어느 단계의 결정 때문인지 근거와 함께 적습니다. 순위가 낮아도 통과입니다
- 시간이 남으면 한 단계의 결정을 바꿔 그 뒤 단계를 다시 실행하고, 바꾸기 전과 비교해 적습니다

**평가 기록**
- 검색 결과 안에 정답 청크가 든 문항 수(필터 없이, 필터를 걸어):
- 답에 정답 낱말이 든 문항 수:
- 순위가 낮거나 "없음"인 문항과 그 까닭:
- 다시 한다면 바꿀 단계와 방법:

**완료 기준**
- `uv run python check_hw00.py` 가 1~7단계를 모두 "통과"로 출력합니다. 7단계는 이 README 의 내 선택 기록과 평가 기록에 빈 칸이 없는지 봅니다

<details>
<summary>힌트</summary>

- 표에서 읽어야 하는 문항(1~4)과 글에서 읽는 문항(5)의 결과가 다른지 봅니다
- 필터를 걸었을 때 순위가 오른 문항과 그대로인 문항이 어떻게 다른지 봅니다
- 1단계와 2단계에서 고른 방식으로 표가 어떻게 남았는지와 표 문항의 결과가 관련되는지 봅니다

</details>

## 12. 제출

제출은 8일차 폴더 `README.md` 의 **제출할 내용**과 **제출 전 확인**을 따릅니다([8일차 과제형 실습](/docs/day08-materials) 08절). push 한 뒤 GitHub 의 `day08_RAG_문서구조화_벡터검색/day08_hw_00_vibe_rag` 폴더에서 아래를 확인합니다.

- 단계 파일 여섯 개: `step1_parse.py` ~ `step6_answer.py`
- `outputs/` 의 파일 여섯 개: `elements.json`, `chunks.json`, `embedding_check.json`, `store_info.json`, `search_results.json`, `answers.json`
- 내 선택 기록과 평가 기록을 채운 이 `README.md`
- 1~7단계의 commit 기록
