# 8일차 과제 HW00 바이브코딩 RAG

보건복지부 「2026 나에게 힘이 되는 복지서비스(청년층)」의 고용지원, 주거지원 23쪽에 관해 질문하면 쪽 번호가 붙은 답을 주는 작은 RAG 를 바이브코딩으로 만듭니다. 오늘 노트북에서 수행한 각 단계를 이번에는 Codex 에 요청해 파이썬 파일로 하나씩 만들고, 단계마다 어떤 기법이 이 문서에 가장 맞는지 근거를 갖고 내가 정합니다. 막히면 강사에게 질문합니다.

## 01. 만들 것과 완료 기준

- **만들 것:** 질문을 넣으면 문서에서 가까운 청크를 찾고, 그 청크만 근거로 답하며 근거의 원본 쪽 번호를 붙여 주는 파이썬 파일 여섯 개(`step1_parse.py` ~ `step6_answer.py`)
- **완료 기준:**
  - `uv run python check_hw00.py` 가 1~7단계를 모두 "통과"로 출력합니다
  - `notes.md` 에 단계마다 Codex 의 추천(기법, 이유, 근거), 내 의견, 최종 결정과 그 이유가 있습니다
  - 단계마다 확인을 마친 뒤 commit 한 기록이 있습니다
- 정답 청크 순위가 낮거나 "없음"이어도 통과입니다. 그 까닭을 `notes.md` 의 7단계 평가 결과에 적습니다.

## 02. 전체 흐름

실무에서 기능을 만드는 순서 그대로 진행합니다.

1. **0단계 요구사항 정리:** 무엇을 만들고, 무엇이 되면 완료인지 `requirements.md` 에 적습니다
2. **1~6단계:** 단계마다 아래 ①~⑦을 순서대로 수행합니다. 단계마다 실제로 돌아가는 파이썬 파일이 생기고, 다음 단계는 앞 단계의 함수나 출력 파일을 이어 씁니다
3. **7단계 평가:** 평가 문항 5개로 전체를 확인하고 결과를 해석합니다
4. **제출:** 14절

| 순서 | 하는 일 | 남는 것 |
|---|---|---|
| ① 유도 질문 | 이 단계에서 이 문서에 가장 적절한 기법이 무엇인지, 그 이유와 근거를 Codex 에 묻습니다 | Codex 의 추천 |
| ② 추천 검토 | 근거가 실제로 확인한 것인지 봅니다(아래 근거 세 종류) | - |
| ③ 내 의견 | 동의하는 점, 다르게 보는 점, 내 목적이나 제약(비용, 속도, 내 컴퓨터 사양, 보여 주고 싶은 기능)을 정리합니다 | `notes.md` |
| ④ 최종 결정 | 쓸 기법을 내가 정합니다. 추천과 달라도 되고, 그때는 왜 다르게 정했는지 적습니다 | `notes.md` |
| ⑤ 구현 계획 | 결정한 방법으로 만들 파일과 함수, 입력과 출력, 확인 방법을 Codex 에게 먼저 받아 읽고 승인합니다 | 채팅의 계획 |
| ⑥ 구현과 확인 | 구현을 맡기고, 내가 터미널에서 실행해 완료 기준과 `check_hw00.py` 로 확인합니다 | 단계 파일, `outputs/` 파일 |
| ⑦ commit | 확인을 마친 뒤 commit 합니다. 메시지에는 무엇을 왜 했는지 적습니다 | commit 기록 |

**근거 세 종류:** Codex 의 추천과 내 결정은 아래 근거 가운데 하나 이상으로 뒷받침합니다. "보통 이렇게 한다"는 근거가 아닙니다. 근거가 부족하면 구현보다 작은 비교 실험을 먼저 요청합니다.

| 근거 | 예 |
|---|---|
| 이 문서에서 직접 확인한 사실 | 표가 있는 쪽, 글자만 뽑았을 때 사라지는 칸, 쪽마다 글자 수 |
| 작은 비교 실험 결과 | 두 방식으로 나눈 청크 수와 정답 낱말이 든 청크, 두 임베딩 모델의 정답 청크 순위 |
| 공식 문서와 오늘 노트북 결과 | Context7 로 찾은 LangChain 문서, 모델 카드, MTEB 점수, 노트북 01~03 의 실행 결과 |

- ①과 ⑤는 같은 채팅에서 이어 갑니다. 단계가 바뀌면 새 채팅을 엽니다
- ⑤는 계획 모드(`/plan`)로 받아도 됩니다([3일차 함께 따라 하기 실습](/docs/day03-practice) 03절)
- ⑥에서 기대와 다르면 지금 결과, 기대한 결과, 고칠 곳을 적어 다시 요청합니다

## 03. 파일과 약속

### 들어 있는 파일

| 파일 | 하는 일 |
|---|---|
| `AGENTS.md` | Codex 가 이 폴더에서 일할 때 지킬 규칙 |
| `requirements.md` | 0단계에 내가 채우는 요구사항 |
| `notes.md` | 단계마다 채우는 선택 기록과 7단계 평가 결과 |
| `check_hw00.py` | `outputs/` 의 파일과 `notes.md` 를 이용해 단계마다 결과를 확인합니다. 고치지 않습니다 |
| `data/youth_welfare_2026.pdf` | 문서(원본 20~42쪽 발췌) |
| `data/pages.json` | 발췌 PDF 의 쪽(1~23)과 원본 쪽(20~42)의 대응 |
| `data/sections.json` | 절 이름(고용지원, 주거지원, 주거대출)과 그 절의 원본 쪽 범위 |
| `data/checks.json` | 평가 문항 5개(질문, 정답 낱말, 정답 쪽) |
| `data/SOURCE.md` | 문서의 출처와 이용 조건 |
| `outputs/` | 단계마다 결과 파일을 저장하는 폴더 |

`AGENTS.md` 는 Codex 가 이 폴더에서 일을 시작할 때 읽는 프로젝트 규칙입니다([3일차 함께 따라 하기 실습](/docs/day03-practice) 04절). 단계마다 기법 선택지와 근거를 먼저 보여 주고 내 결정을 기다리기, LangChain 으로 만들기, Context7 로 최신 문서 찾기, 아래 약속 지키기, LLM 이 자주 하는 코딩 실수를 막는 원칙(Andrej Karpathy 의 지적에서 나온 네 원칙)을 미리 적어 두었습니다. 같은 말을 요청마다 되풀이하지 않으려고 둔 것입니다. 진행하며 내 프로젝트에 필요한 규칙이 생기면 더 적어도 됩니다.

### 단계마다 만들 파일과 약속

단계 파일은 이 폴더에 만들고, 실행하면 출력 파일을 `outputs/` 에 저장합니다. 다음 단계는 앞 단계의 함수를 import 하거나 출력 파일을 읽어 이어 씁니다. `check_hw00.py` 가 출력 파일을 읽으므로 파일 이름과 형식을 지킵니다.

| 단계 | 만들 파일 | 다음 단계가 쓰는 함수 | 읽는 것 | 저장하는 것 |
|---|---|---|---|---|
| 1 문서 파싱 | `step1_parse.py` | `parse_pdf(path)`: Document 리스트 | `data/youth_welfare_2026.pdf`, `data/pages.json`, `data/sections.json` | `outputs/elements.json` |
| 2 청크 나누기 | `step2_chunk.py` | `make_chunks(elements)`: Document 리스트 | `outputs/elements.json` | `outputs/chunks.json` |
| 3 임베딩 | `step3_embed.py` | `get_embeddings()`: LangChain 임베딩 객체 | - | `outputs/embedding_check.json` |
| 4 적재 | `step4_store.py` | `get_store()`: LangChain 벡터 DB 객체 | `outputs/chunks.json`, `get_embeddings` | `outputs/store_info.json` |
| 5 검색 | `step5_search.py` | `search(question, k, filter)`: Document 리스트 | `get_store`, `data/checks.json` | `outputs/search_results.json` |
| 6 근거가 붙은 답 | `step6_answer.py` | `answer(question)`: 답 딕셔너리 | `search`, `data/checks.json` | `outputs/answers.json` |

출력 파일의 형식:

- **Document 하나:** `{"page_content": "글", "metadata": {"page": 26, "section": "고용지원", ...}}`. `page` 는 원본 쪽 번호(20~42)이고, 로더가 매긴 발췌 PDF 의 쪽 번호는 `data/pages.json` 으로 바꿔 넣습니다. `section` 은 그 쪽이 포함된 절 이름이고 `data/sections.json` 의 쪽 범위로 정합니다(1단계에서 붙이고 2단계 청크까지 이어 갑니다). `metadata` 에 다른 값(요소 종류 `category` 등)이 더 있어도 됩니다
- **`elements.json`, `chunks.json`:** Document 리스트
- **`embedding_check.json`:** `{"model": "모델 이름", "dim": 벡터 차원 수}`
- **`store_info.json`:** `{"db": "chroma" 또는 "pgvector", "name": "컬렉션이나 표 이름", "count": 적재한 청크 수}`
- **`search_results.json`:** 평가 문항마다 `{"question": "질문", "results": [필터 없이 찾은 Document, ...], "filter": {걸었던 조건}, "filtered_results": [필터를 걸어 찾은 Document, ...]}`. `filter` 는 벡터 DB 에 넘긴 조건을 그대로 적습니다(예: `{"section": "고용지원"}`)
- **`answers.json`:** 평가 문항마다 `{"question": "질문", "answer": "답 글", "pages": [근거로 쓴 원본 쪽 번호]}`

`search_results.json` 과 `answers.json` 의 질문은 `data/checks.json` 의 질문을 그대로 씁니다.

### 평가 문항

`data/checks.json` 에 있는 문항입니다. 정답 쪽은 원본 쪽 번호입니다.

| 문항 | 질문 | 정답 낱말 | 정답 쪽 | 표에서 읽기 |
|---|---|---|---|---|
| 1 | 국민취업지원제도 Ⅰ유형에서 부양가족이 없는 참여자가 받는 구직촉진수당은 한 달에 얼마입니까? | 60만 원 | 20 | 예 |
| 2 | 국민내일배움카드로 훈련을 받을 때 근로장려금 수급자는 훈련비를 최대 몇 퍼센트까지 지원받습니까? | 92.5% | 21 | 예 |
| 3 | 창업기숙사 서울센터의 정원은 몇 명입니까? | 53명 | 26 | 예 |
| 4 | 해외일경험지원사업(WELL)으로 호주에 가면 국가별 지원금은 얼마입니까? | 200만 원 | 29 | 예 |
| 5 | 청년월세 지원으로 받을 수 있는 임대료 지원 한도는 모두 얼마입니까? | 480만 원 | 42 | 아니요 |

## 04. 준비

① `uv run 업데이트.py` 로 받은 `내작업/day08_RAG_문서구조화_벡터검색/day08_hw_00_vibe_rag` 폴더를 VS Code 의 **File > Open Folder** 로 엽니다. Codex 는 연 폴더의 `AGENTS.md` 를 읽습니다. 이 폴더의 터미널에서 실행하는 `uv run` 은 저장소의 파이썬 환경을 그대로 씁니다.

② Codex 모델 버튼이 `GPT-6 Luna High`, 권한 버튼이 **Full access** 인지 봅니다([3일차 함께 따라 하기 실습](/docs/day03-practice) 01절).

③ 키와 DB 접속 주소는 8일차 폴더의 `.env` 를 그대로 씁니다. 이 폴더에는 `.env` 를 만들지 않습니다.

④ Context7 MCP 를 Codex 에 연결합니다. Context7 은 라이브러리의 최신 공식 문서를 찾아 Codex 에 넣어 주는 MCP 입니다. `AGENTS.md` 는 LangChain 코드를 쓰기 전에 Context7 로 최신 문서를 찾게 합니다. 아래는 Context7 공식 문서의 Codex 설정입니다(2026-12-13 확인, [Context7 MCP Clients](https://context7.com/docs/resources/all-clients) 의 OpenAI Codex, [upstash/context7](https://github.com/upstash/context7)).

- [context7.com/dashboard](https://context7.com/dashboard?tab=settings) 에 가입하고 API 키를 받습니다. 무료 플랜으로 한 달에 1,000번 호출할 수 있습니다([Plans & Pricing](https://context7.com/docs/plans-pricing))
- [3일차 함께 따라 하기 실습](/docs/day03-practice) 06절 ②와 같은 방법으로 `config.toml` 을 열고 맨 아래에 빈 줄을 하나 둔 뒤 아래 네 줄을 넣습니다. `YOUR_API_KEY` 를 받은 키로 바꿉니다. 이 파일은 내 컴퓨터의 Codex 설정 파일이라 GitHub 에 올라가지 않습니다
- 저장한 뒤 VS Code 를 완전히 닫았다가 다시 열고, 새 채팅에서 `/mcp` 를 입력해 목록에 `context7` 이 보이는지 확인합니다. 시작할 때 시간 초과 오류가 나면 `startup_timeout_sec` 을 `40` 으로 늘립니다(공식 문서)
- Windows 에서 목록에 `context7` 이 없으면 `command`, `args` 두 줄을 `command = "cmd"`, `args = ["/c", "npx", "-y", "@upstash/context7-mcp", "--api-key", "YOUR_API_KEY"]` 로 바꾸고 VS Code 를 완전히 닫았다가 다시 엽니다. 공식 문서의 Windows 안내("Use `cmd` to run npx")이고, [3일차 함께 따라 하기 실습](/docs/day03-practice) 06절의 Playwright MCP 와 같은 방법입니다

```toml 설정 파일 (~/.codex/config.toml)
[mcp_servers.context7]
command = "npx"
args = ["-y", "@upstash/context7-mcp", "--api-key", "YOUR_API_KEY"]
startup_timeout_sec = 20
```

⑤ 새 채팅에서 `AGENTS.md` 의 규칙을 알고 있는지 물어 확인합니다.

## 05. 0단계 요구사항 정리

- **목표:** 이 RAG 를 누가 쓰고 무엇을 해결하는지, 무엇이 되면 완료인지 정합니다
- **할 일:** `requirements.md` 의 3줄 요구사항과 요구사항 체크리스트를 내 말로 채웁니다. 01절의 완료 기준과 03절의 약속을 체크리스트에 담습니다
- **완료 기준:** 체크리스트 항목이 모두 예 또는 아니요로 답할 수 있는 문장입니다
- **commit:** `requirements.md`

<details>
<summary>힌트</summary>

- 3줄 요구사항과 요구사항 체크리스트는 [3일차 함께 따라 하기 실습](/docs/day03-practice) 03절과 같은 방법입니다
- 문서를 PDF 뷰어로 열어 어떤 정보가 있는지 먼저 훑어봅니다. 대상 사용자가 실제로 물어볼 질문을 떠올려 봅니다

</details>

## 06. 1단계 문서 파싱

- **목표:** PDF 에서 글과 표를 읽어 원본 쪽 번호(`page`)와 절 이름(`section`)을 붙인 Document 리스트로 만들고 `outputs/elements.json` 에 저장합니다
- **에이전트에게 물어볼 것(내 말로 묻기):**
  - 이 PDF 에서 표가 있는 쪽은 어디이고, 글자만 뽑으면 표의 어떤 정보가 사라지는지
  - `PyPDFLoader` 와 Document Parse(`UpstageDocumentParseLoader`) 가운데 이 문서에 맞는 것과 그 이유, 근거
  - 쪽 단위와 요소 단위 가운데 어느 단위로 받을지
- **근거로 볼 것:** 두 방식으로 표가 있는 쪽 하나를 뽑아 나란히 비교한 출력
- **완료 기준:**
  - `uv run python step1_parse.py` 가 첫 항목을 받은 그대로 출력하고 `outputs/elements.json` 을 저장합니다
  - `uv run python check_hw00.py 1` 이 "통과"를 출력합니다
- **commit:** `step1_parse.py`, `outputs/elements.json`, `notes.md`

<details>
<summary>힌트</summary>

- 노트북 01(`day08_01_parse_chunk.ipynb`) 기초 1의 글자만 뽑기와 Document Parse 비교, 응용 1
- 라이브러리: `langchain_community` 의 `PyPDFLoader`, `langchain_upstage` 의 `UpstageDocumentParseLoader`
- 로더가 매기는 쪽 번호가 0부터인지 1부터인지 확인한 뒤 `data/pages.json` 으로 원본 쪽 번호로 바꿉니다
- 표가 많은 쪽은 원본 21, 26, 29쪽입니다
- `UpstageDocumentParseLoader` 는 `coordinates` 의 기본값이 `True` 라 요소의 좌표(`x`, `y` 를 담은 딕셔너리의 리스트)를 `metadata` 에 넣습니다. Chroma 는 `metadata` 의 리스트 값에 글, 숫자, 참거짓만 받으므로 딕셔너리가 든 좌표 리스트가 있으면 적재할 때 오류가 납니다. 좌표가 필요 없으면 노트북 01 기초 1처럼 `coordinates=False` 로 끕니다

</details>

## 07. 2단계 청크 나누기

- **목표:** 1단계 결과를 청크로 나눠 `outputs/chunks.json` 에 저장합니다
- **에이전트에게 물어볼 것(내 말로 묻기):**
  - 고정 길이, 재귀적 나누기, 요소 단위 등 가운데 이 문서에 맞는 방식과 그 이유, 근거
  - 길이로 나눈다면 청크 크기와 겹침을 얼마로 할지, 왜 그 값인지
  - 표 하나가 두 청크로 갈라지지 않게 할 수 있는지
- **근거로 볼 것:** 두 방식으로 나눈 청크 수와 글자 수, 정답 낱말이 든 청크(`check_hw00.py 2` 의 표)
- **완료 기준:**
  - `uv run python step2_chunk.py` 가 `outputs/elements.json` 을 읽어 첫 청크를 출력하고 `outputs/chunks.json` 을 저장합니다
  - `uv run python check_hw00.py 2` 가 "통과"를 출력하고, 문항마다 정답 청크 수가 1 이상입니다
- **commit:** `step2_chunk.py`, `outputs/chunks.json`, `notes.md`

<details>
<summary>힌트</summary>

- 노트북 01 기초 2(청크 나누기), 응용 2(요소 단위 청크)
- 라이브러리: `langchain_text_splitters` 의 `RecursiveCharacterTextSplitter`. 요소 단위는 요소 하나를 청크 하나로 씁니다
- 정답 청크 수가 0인 문항이 있으면 그 문항의 정답 쪽 청크를 열어 정답 낱말이 어디로 갔는지 봅니다

</details>

## 08. 3단계 임베딩

- **목표:** 청크와 질문을 벡터로 바꿀 임베딩 모델을 정하고, `get_embeddings()` 로 만들어 씁니다
- **에이전트에게 물어볼 것(내 말로 묻기):**
  - Solar(`solar-embedding-2`)와 로컬 임베딩 모델(`hotchpotch/bekko-embedding-v1-a25m`) 가운데 이 과제에 맞는 것과 그 이유, 근거
  - 질문용과 문서용을 나눠 임베딩하는지, 돌려받는 벡터가 정규화되어 있는지(길이 1)
  - 고른 모델의 벡터 차원과 최대 입력 길이가 이 문서의 청크에 맞는지
- **근거로 볼 것:** 모델 카드, MTEB 한국어 점수, 노트북 02의 결과, 평가 문항 질문 하나와 정답 청크의 코사인 유사도
- **완료 기준:**
  - `uv run python step3_embed.py` 가 질문 하나의 벡터 앞부분과 차원, 벡터 길이를 출력하고 `outputs/embedding_check.json` 을 저장합니다
  - `uv run python check_hw00.py 3` 이 "통과"를 출력합니다
- **commit:** `step3_embed.py`, `outputs/embedding_check.json`, `notes.md`

<details>
<summary>힌트</summary>

- 노트북 01 기초 3(벡터와 임베딩), 노트북 02(`day08_02_embedding_supabase.ipynb`)의 로컬 임베딩과 MTEB 보는 법
- 라이브러리: `langchain_upstage` 의 `UpstageEmbeddings`, `langchain_huggingface` 의 `HuggingFaceEmbeddings`
- 모델을 바꾸면 청크를 모두 다시 임베딩해야 합니다. 4단계를 시작하기 전에 정합니다

</details>

## 09. 4단계 적재

- **목표:** 청크를 임베딩해 벡터 DB 에 적재하고, `get_store()` 로 다시 열어 쓸 수 있게 합니다
- **에이전트에게 물어볼 것(내 말로 묻기):**
  - Chroma 와 Supabase pgvector 가운데 이 과제에 맞는 것과 그 이유, 근거
  - 거리 기준(코사인, 유클리드, 내적)을 무엇으로 정할지와 3단계 모델의 정규화와의 관계
  - 다시 실행해도 같은 청크가 두 번 들어가지 않게 하는 방법
  - 5단계에서 거를 `metadata`(`section`, `page`)를 어떻게 저장할지(Supabase 는 표의 열로 둘지)
- **근거로 볼 것:** 노트북 02, 03의 적재 결과, Context7 로 찾은 `Chroma` 또는 `PGVectorStore` 문서
- **완료 기준:**
  - `uv run python step4_store.py` 가 적재한 청크 수를 출력하고 `outputs/store_info.json` 을 저장합니다
  - 한 번 더 실행해도 청크 수가 그대로입니다
  - `uv run python check_hw00.py 4` 가 "통과"를 출력합니다
- **commit:** `step4_store.py`, `outputs/store_info.json`, `notes.md`

<details>
<summary>힌트</summary>

- 노트북 02의 Supabase 표 만들기와 조회, 노트북 03(`day08_03_store_search.ipynb`) 기초 1(적재), 기초 4(내 컴퓨터에 저장하는 벡터 DB Chroma)
- 라이브러리: `langchain_chroma` 의 `Chroma`, `langchain_postgres` 의 `PGVectorStore`
- Supabase 를 쓰면 이 과제용 새 표를 만들고 8일차의 `chunks` 표는 그대로 둡니다. Chroma 는 `chroma_db/` 폴더에 저장합니다

</details>

## 10. 5단계 검색과 메타데이터 필터링

- **목표:** 질문과 가까운 청크를 찾는 `search(question, k, filter)` 를 만들고, 평가 문항 5개의 질문마다 필터 없이 한 번, 메타데이터 필터를 걸어 한 번 검색해 `outputs/search_results.json` 에 함께 저장합니다
- **메타데이터 필터링:** 검색할 때 청크의 `metadata` 값(이 과제에서는 `section`, `page` 등)에 조건을 걸어, 그 조건에 맞는 청크 안에서만 유사도 검색을 하는 것입니다. 유사도는 뜻이 가까운지를, 필터는 조건에 맞는지를 봅니다. 다른 문서나 다른 분야의 청크가 섞이지 않게 하거나, 특정 쪽이나 최신 문서만 찾을 때 씁니다. 여기서는 앱에서 사용자가 분야(고용지원, 주거지원, 주거대출)를 골라 묻는 상황으로 생각합니다
- **에이전트에게 물어볼 것(내 말로 묻기):**
  - 상위 k 를 몇으로 할지와 그 이유, 근거
  - 이 문서에서 어떤 `metadata` 로 좁히면 검색이 나아지는지, 그 근거
  - Chroma 와 Supabase pgvector 는 필터 문법과 거를 수 있는 키가 어떻게 다른지(조건 여러 개를 함께 거는 법 포함)
- **근거로 볼 것:** 필터 없이와 필터를 걸었을 때의 정답 청크 순위(`check_hw00.py 5` 의 표), k 를 바꿔 본 결과, Context7 로 찾은 필터 문법 문서, 노트북 03의 정답 청크 순위 점검
- **완료 기준:**
  - `uv run python step5_search.py` 가 평가 문항마다 필터 없이 찾은 결과와 필터를 걸어 찾은 결과의 쪽, `section`, 유사도를 출력하고 `outputs/search_results.json` 을 저장합니다
  - 필터를 걸어 찾은 결과가 모두 그 조건에 맞습니다
  - `uv run python check_hw00.py 5` 가 "통과"를 출력합니다
- **commit:** `step5_search.py`, `outputs/search_results.json`, `notes.md`

<details>
<summary>힌트</summary>

- 노트북 03 기초 2(유사도 검색), 응용 2(정답 청크 순위 점검)
- 벡터 DB 객체의 `similarity_search_with_score` 에 `filter` 를 넘깁니다. 같다는 조건은 `{"section": "고용지원"}` 꼴이고, 범위나 목록 조건(`$gte`, `$in` 등)과 여러 조건을 함께 거는 법은 벡터 DB 마다 다르니 Context7 로 확인합니다
- Chroma 는 `metadata` 에 넣은 키로 바로 거릅니다. Supabase(`PGVectorStore`)는 `metadata_columns` 로 표의 열로 둔 키는 열 값으로 비교해 빠르고 색인을 걸 수 있고, 나머지 키는 `langchain_metadata` JSON 안의 값으로 비교합니다
- 정답 청크 순위가 "없음"인 문항은 1~4단계 가운데 어디서 정답이 빠졌는지 거꾸로 따라가 봅니다

</details>

## 11. 6단계 근거가 붙은 답

- **목표:** 검색한 청크만 근거로 답하고 근거의 원본 쪽 번호를 붙이는 `answer(question)` 를 만들고, 평가 문항 5개의 답을 `outputs/answers.json` 에 저장합니다
- **에이전트에게 물어볼 것(내 말로 묻기):**
  - 근거 청크를 모델에 어떤 형식으로 넘기고, 근거 번호와 쪽을 답에 어떻게 붙일지
  - 근거에 답이 없을 때 어떻게 답하게 할지
  - 시스템 프롬프트에 넣을 규칙과 그 이유
- **근거로 볼 것:** 노트북 03의 근거가 붙은 답, 문서에 없는 질문 하나를 넣어 본 답
- **완료 기준:**
  - `uv run python step6_answer.py` 가 평가 문항마다 답과 쪽 번호를 출력하고 `outputs/answers.json` 을 저장합니다
  - 문서에 없는 질문 하나에도 지어낸 답이 아니라 근거에 없다는 답이 나옵니다
  - `uv run python check_hw00.py 6` 이 "통과"를 출력합니다
- **commit:** `step6_answer.py`, `outputs/answers.json`, `notes.md`

<details>
<summary>힌트</summary>

- 노트북 03 기초 3(검색 결과로 답하기), 응용 3(쪽 번호가 붙은 답)
- 라이브러리: `langchain_upstage` 의 `ChatUpstage`(`solar-mini-4-5`), `langchain_core` 의 `ChatPromptTemplate`
- 답에 붙은 쪽을 PDF 에서 열어 답이 정말 그 쪽에 있는지 눈으로 확인합니다

</details>

## 12. 7단계 평가 문항으로 전체 확인

- **목표:** 평가 문항 5개로 전체 결과를 보고, 결과가 왜 그렇게 나왔는지 해석합니다
- **할 일:**
  - `uv run python check_hw00.py` 로 1~6단계를 한 번에 확인합니다
  - `notes.md` 의 7단계 평가 결과를 채웁니다. 순위가 낮거나 "없음"인 문항은 어느 단계의 결정 때문인지 근거와 함께 적습니다
  - 시간이 남으면 한 단계의 결정을 바꿔 그 뒤 단계를 다시 실행하고, 바꾸기 전과 비교해 `notes.md` 에 적습니다
- **완료 기준:** `uv run python check_hw00.py` 가 1~7단계를 모두 "통과"로 출력합니다
- **commit:** `notes.md`

<details>
<summary>힌트</summary>

- 표에서 읽어야 하는 문항(1~4)과 글에서 읽는 문항(5)의 결과가 다른지 봅니다
- 필터를 걸었을 때 순위가 오른 문항과 그대로인 문항이 어떻게 다른지 봅니다
- 1단계와 2단계에서 고른 방식으로 표가 어떻게 남았는지와 표 문항의 결과가 관련되는지 봅니다

</details>

## 13. commit 하는 법

단계마다 완료 기준을 확인한 뒤 이 폴더의 터미널에서 commit 합니다. 이 폴더에서 `git add .` 를 하면 이 폴더의 파일만 담깁니다. `git status` 에 `.env` 로 시작하는 파일이 보이면 멈추고 강사에게 알립니다.

```bash
git status
git add .
git commit -m "1단계 문서 파싱: (고른 기법)을 (확인한 근거)로 골라 elements.json 저장"
```

commit 메시지는 몇 단계에서 무엇을 왜 했는지 한 문장으로 씁니다. Codex 에 commit 을 맡겨도 됩니다.

## 14. 제출

제출은 8일차 폴더 `README.md` 의 **제출할 내용**과 **제출 전 확인**을 따릅니다([8일차 과제형 실습](/docs/day08-materials) 08절). 8일차 README 의 바이브코딩 과제(HW00) 칸을 채워 commit, push 하고, 플로우업에는 8일차 폴더 주소 하나를 냅니다.

push 한 뒤 GitHub 의 `day08_RAG_문서구조화_벡터검색/day08_hw_00_vibe_rag` 폴더에서 이 과제의 파일을 확인합니다.

- 단계 파일 여섯 개: `step1_parse.py` ~ `step6_answer.py`
- `outputs/` 의 파일 여섯 개: `elements.json`, `chunks.json`, `embedding_check.json`, `store_info.json`, `search_results.json`, `answers.json`
- `requirements.md`, `notes.md`
- 0~7단계의 commit 기록

**평가 기준:**
- 단계 파일 여섯 개와 `outputs/` 파일이 있고 `check_hw00.py` 가 1~7단계를 통과합니다
- `notes.md` 에 단계마다 Codex 의 추천과 그 근거(무엇을 확인했는지와 결과)가 있습니다
- `notes.md` 에 단계마다 내 의견과 최종 결정이 근거와 함께 있습니다
- 0~7단계가 단계마다 확인 뒤 commit 되어 있습니다
- 7단계 평가 결과에 순위가 낮거나 "없음"인 문항의 까닭이 근거와 함께 있습니다
