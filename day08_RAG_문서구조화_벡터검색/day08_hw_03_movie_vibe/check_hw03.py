"""8일차 과제 HW03 확인 스크립트: 단계마다 저장한 파일이 약속한 형식인지, 필터 결과가 조건에 맞는지 봅니다.

이 폴더(day08_hw_03_movie_vibe)의 터미널에서 실행합니다. 이 파일은 고치지 않습니다.
  uv run python check_hw03.py      모든 단계를 확인합니다
  uv run python check_hw03.py 5    5단계만 확인합니다(1~8)

TMDB 나 다른 API 를 부르지 않고, 벡터 DB 에 접속하지 않으며, 화면을 띄우지 않습니다. outputs/ 의 파일, streamlit_app.py, README.md 만 읽습니다.
- 1단계와 7단계는 이 폴더의 파일에 API 키처럼 보이는 글(TMDB 읽기 전용 토큰이나 32자리 API 키 꼴)이 없는지도 봅니다.
- 5, 6단계는 필터를 걸어 찾은 결과가 모두 filter 조건에 맞는지 봅니다. 판정하지 못하는 조건은 눈으로 확인하라고 안내합니다.
- 미션마다 확인하는 질문 수는 README 03절의 기본안(필수 미션) 기준이고, 맨 위 SEARCH_MINIMUM, ANSWER_MINIMUM 에 있습니다.
- 7단계는 streamlit_app.py 의 코드를 읽기만 합니다(실행하지 않음). 화면은 직접 띄워 확인합니다.
- 8단계는 README.md 의 "내 선택 기록", "평가 기록" 칸에서 빈 칸을 셉니다(칸 이름 다음 줄에 들여 쓴 글은 그 칸의 값으로 칩니다).
"""

import ast
import json
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "outputs"
META_KEYS = {"id": int, "title": str, "release_date": str, "release_month": int, "vote_average": (int, float), "vote_count": int, "original_language": str}
MOVIE_KEYS = {"id": int, "title": str, "overview": str, "release_date": str, "genres": list, "vote_average": (int, float), "vote_count": int, "original_language": str}
NOTICE = "This product uses the TMDB API but is not endorsed or certified by TMDB."
# 미션마다 저장할 질문 수의 하한입니다(README 03절의 기본안). 강사가 필수 미션을 바꾸면 이 두 줄만 고칩니다
SEARCH_MINIMUM = {"A": 1, "B": 2, "C": 2}  # 5단계 search_results.json 의 미션 A, B, C 질문 수(0 이면 확인하지 않음)
ANSWER_MINIMUM = {"questions": 3, "filtered": 2}  # 6단계 answers.json 의 질문 수와 그 가운데 필터가 걸린 질문 수(미션 D, E)
RECORD_TITLES = ("**내 선택 기록**", "**평가 기록**")  # README.md 에서 학생이 채우는 기록 칸 묶음의 제목
RECORD_COUNT = 8  # 1~7단계의 내 선택 기록 7곳과 8단계의 평가 기록 1곳
KEY_PATTERNS = [re.compile(r"eyJ[A-Za-z0-9_-]{30,}"), re.compile(r"(?<![0-9a-fA-F])[0-9a-f]{32}(?![0-9a-fA-F])")]


def normalize(text):
    """띄어쓰기를 지우고 영문을 소문자로 바꿉니다."""
    return "".join(unicodedata.normalize("NFKC", str(text)).split()).casefold()


def load(name):
    """outputs/ 의 JSON 파일을 읽습니다. 파일이 없으면 None 입니다."""
    path = OUT / name
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def report(step, title, problems):
    """단계 결과를 한 줄로 출력하고 통과 여부를 돌려줍니다."""
    if problems:
        print(f"[{step}단계 {title}] 아직: {problems[0]}")
        return False
    print(f"[{step}단계 {title}] 통과")
    return True


def key_leaks():
    """이 폴더의 .py, .md, .json, .txt 파일에서 API 키처럼 보이는 글이 있는 파일 이름을 돌려줍니다."""
    found = []
    for path in sorted(HERE.rglob("*")):
        if path.suffix not in (".py", ".md", ".json", ".txt", ".toml") or "chroma_db" in path.parts or path.name == "check_hw03.py":
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        if any(pattern.search(text) for pattern in KEY_PATTERNS):
            found.append(str(path.relative_to(HERE)))
    return found


def type_problem(item, keys, name):
    """딕셔너리 item 에 keys 의 키가 약속한 값의 종류로 있는지 보고, 문제가 있으면 글 하나를 돌려줍니다."""
    for key, kind in keys.items():
        value = item.get(key)
        if isinstance(value, bool) or not isinstance(value, kind):
            return f"{name} 의 {key} 가 {value!r} 입니다. README 의 출력 파일 형식을 봅니다"
    return None


def step1():
    """outputs/genres.json: 키 확인 호출로 받은 장르 목록."""
    data = load("genres.json")
    if data is None:
        return report(1, "API 키 발급과 확인", ["outputs/genres.json 이 없습니다"])
    problems = []
    genres = data.get("genres") if isinstance(data, dict) else None
    if not isinstance(genres, list) or not genres or not all(isinstance(g, dict) and isinstance(g.get("id"), int) and isinstance(g.get("name"), str) for g in genres):
        problems.append('genres.json 은 장르 목록 API 가 돌려준 그대로({"genres": [{"id": 번호, "name": 이름}, ...]})여야 합니다')
    elif not any(re.search("[가-힣]", g["name"]) for g in genres):
        problems.append("장르 이름이 한국어가 아닙니다. 요청에 한국어 언어 조건을 넣었는지 봅니다")
    else:
        print(f"장르 {len(genres)}개: {', '.join(g['name'] for g in genres)}")
    leaks = key_leaks()
    if leaks:
        problems.append(f"API 키처럼 보이는 글이 있는 파일: {leaks}. 키는 8일차 폴더의 .env 에만 둡니다")
    return report(1, "API 키 발급과 확인", problems)


def genre_names():
    """genres.json 의 장르 이름 집합입니다. 없으면 빈 집합입니다."""
    data = load("genres.json") or {}
    return {g.get("name") for g in data.get("genres", []) if isinstance(g, dict)}


def step2():
    """outputs/movies.json: 2026년 개봉 영화 수집 결과."""
    movies = load("movies.json")
    if movies is None:
        return report(2, "수집", ["outputs/movies.json 이 없습니다"])
    if not isinstance(movies, list) or not movies:
        return report(2, "수집", ["movies.json 은 영화 딕셔너리를 담은 리스트여야 합니다"])
    problems = []
    names = genre_names()
    for n, movie in enumerate(movies, start=1):
        problem = type_problem(movie, MOVIE_KEYS, f"{n}번째 영화") if isinstance(movie, dict) else f"{n}번째 영화가 딕셔너리가 아닙니다"
        if problem:
            problems.append(problem)
            break
        if not movie["release_date"].startswith("2026-"):
            problems.append(f"{n}번째 영화({movie['title']})의 개봉일이 {movie['release_date']} 입니다. 2026년 개봉작만 모읍니다")
            break
        if not movie["overview"].strip():
            problems.append(f"{n}번째 영화({movie['title']})의 줄거리가 비어 있습니다")
            break
        if names and not set(movie["genres"]) <= names:
            problems.append(f"{n}번째 영화의 장르 {movie['genres']} 에 genres.json 에 없는 이름이 있습니다")
            break
    ids = [movie.get("id") for movie in movies if isinstance(movie, dict)]
    if len(set(ids)) != len(ids):
        problems.append("영화 번호(id)가 겹치는 영화가 있습니다. 여러 쪽에 같은 영화가 다시 나왔는지 봅니다")
    if len(movies) < 30:
        problems.append(f"영화가 {len(movies)}편입니다. 30편 이상 모읍니다")
    if not problems:
        months = {}
        for movie in movies:
            month = int(movie["release_date"][5:7])
            months[month] = months.get(month, 0) + 1
        lengths = [len(movie["overview"]) for movie in movies]
        print(f"영화 {len(movies)}편, 개봉 월마다 편수 {dict(sorted(months.items()))}")
        print(f"줄거리 글자 수: 가장 짧은 것 {min(lengths)}, 평균 {sum(lengths) // len(lengths)}, 가장 긴 것 {max(lengths)}")
    return report(2, "수집", problems)


def doc_problem(item, name):
    """Document 딕셔너리({"page_content", "metadata"})의 형식 문제를 글 하나로 돌려줍니다. 문제가 없으면 None 입니다."""
    if not isinstance(item, dict) or not isinstance(item.get("page_content"), str) or not isinstance(item.get("metadata"), dict):
        return f"{name} 에 page_content(글)와 metadata(딕셔너리)가 없습니다"
    metadata = item["metadata"]
    problem = type_problem(metadata, META_KEYS, f"{name} 의 metadata")
    if problem:
        return problem
    if metadata["release_month"] != int(metadata["release_date"][5:7]):
        return f"{name} 의 release_month({metadata['release_month']})가 개봉일 {metadata['release_date']} 의 월과 다릅니다"
    genres = metadata.get("genres")
    if not (isinstance(genres, str) or (isinstance(genres, list) and all(isinstance(g, str) for g in genres))):
        return f"{name} 의 metadata genres 는 글이나 글의 리스트입니다"
    return None


def step3():
    """outputs/documents.json: 영화 하나가 Document 하나."""
    docs = load("documents.json")
    if docs is None:
        return report(3, "Document 만들기", ["outputs/documents.json 이 없습니다"])
    if not isinstance(docs, list) or not docs:
        return report(3, "Document 만들기", ["documents.json 은 Document 리스트여야 합니다"])
    problems = []
    movies = load("movies.json")
    if isinstance(movies, list) and len(docs) != len(movies):
        problems.append(f"Document {len(docs)}개와 영화 {len(movies)}편의 수가 다릅니다. 영화 하나가 Document 하나입니다")
    for n, doc in enumerate(docs, start=1):
        problem = doc_problem(doc, f"{n}번째 Document")
        if not problem and normalize(doc["metadata"]["title"]) not in normalize(doc["page_content"]):
            problem = f"{n}번째 Document 의 글에 제목이 없습니다"
        if problem:
            problems.append(problem)
            break
    if not problems:
        print(f"Document {len(docs)}개, metadata 키 {sorted(docs[0]['metadata'])}")
    return report(3, "Document 만들기", problems)


def step4():
    """outputs/store_info.json: 임베딩과 적재 결과."""
    info = load("store_info.json")
    if info is None:
        return report(4, "임베딩과 적재", ["outputs/store_info.json 이 없습니다"])
    problems = []
    if not isinstance(info, dict) or info.get("db") not in ("chroma", "pgvector") or not isinstance(info.get("name"), str) or not isinstance(info.get("count"), int) or not isinstance(info.get("embedding_model"), str):
        problems.append('store_info.json 은 {"db": "chroma" 또는 "pgvector", "name": 이름, "count": 영화 수, "embedding_model": 모델 이름} 꼴이어야 합니다')
    else:
        docs = load("documents.json")
        expected = len(docs) if isinstance(docs, list) else None
        print(f"벡터 DB {info['db']}, 이름 {info['name']}, 임베딩 모델 {info['embedding_model']}, 적재한 영화 {info['count']}편, documents.json {expected}개")
        if expected is not None and info["count"] != expected:
            problems.append(f"적재한 영화 수({info['count']})가 documents.json 의 수({expected})와 다릅니다. 같은 영화가 두 번 들어갔거나 빠졌는지 봅니다")
    return report(4, "임베딩과 적재", problems)


class Unreadable(Exception):
    """이 스크립트가 판정하지 못하는 필터 조건입니다. 그 결과는 눈으로 확인합니다."""


def like(actual, pattern):
    """$like 조건: % 는 아무 글자 여러 개, _ 는 아무 글자 하나입니다."""
    regex = "".join(".*" if c == "%" else "." if c == "_" else re.escape(c) for c in pattern)
    return re.fullmatch(regex, str(actual), flags=re.S) is not None


def compare(op, actual, target):
    """필터 연산자 하나로 actual 이 target 조건에 맞는지 봅니다. 판정하지 못하는 조건이면 Unreadable 입니다.

    Chroma 1.5.9 와 PGVectorStore(langchain-postgres 0.0.19)의 연산자를 읽습니다.
    리스트 값에는 $contains, $not_contains(Chroma)만 판정합니다. 리스트 값에 건 $eq, $in 같은 조건을
    벡터 DB 가 어떻게 판정하는지는 설치된 소스에서 확인하지 못해 눈으로 확인하게 둡니다.
    """
    if op == "$exists":
        return (actual is not None) == target
    if op in ("$contains", "$not_contains"):
        if not isinstance(actual, list):
            raise Unreadable(f"리스트가 아닌 값에 건 {op}")
        return (target in actual) == (op == "$contains")
    if isinstance(actual, list):
        raise Unreadable(f"리스트 값에 건 {op}")
    if op == "$eq":
        return actual == target
    if op == "$ne":
        return actual != target
    if op == "$in":
        return actual in target
    if op == "$nin":
        return actual not in target
    if actual is None:
        return False
    if op == "$like":
        return like(actual, target)
    if op == "$ilike":
        return like(str(actual).casefold(), str(target).casefold())
    try:
        if op == "$gt":
            return actual > target
        if op == "$gte":
            return actual >= target
        if op == "$lt":
            return actual < target
        if op == "$lte":
            return actual <= target
        if op == "$between":
            return target[0] <= actual <= target[1]
    except TypeError:
        raise Unreadable(f"값의 종류가 다른 {op} 비교") from None
    raise Unreadable(f"{op} 연산자")


def matches(metadata, condition):
    """metadata 가 필터 조건(같다는 조건, $eq 같은 연산자, $and, $or, $not)에 맞으면 True 입니다."""
    for key, value in condition.items():
        if key == "$and":
            ok = all(matches(metadata, part) for part in value)
        elif key == "$or":
            ok = any(matches(metadata, part) for part in value)
        elif key == "$not":
            parts = value if isinstance(value, list) else [value]  # PGVectorStore 는 리스트면 모두 아닌지 봅니다
            ok = not any(matches(metadata, part) for part in parts)
        elif key.startswith("$"):
            raise Unreadable(f"{key} 연산자")
        elif isinstance(value, dict):
            ok = all(compare(op, metadata.get(key), target) for op, target in value.items())
        else:
            ok = compare("$eq", metadata.get(key), value)
        if not ok:
            return False
    return True


def count_outside(items, condition, name):
    """조건에 맞지 않는 결과의 수입니다. 판정하지 못하는 조건이면 눈으로 확인하라는 안내를 출력하고 None 을 돌려줍니다."""
    try:
        return sum(1 for item in items if not matches(item["metadata"], condition))
    except Unreadable as reason:
        print(f"안내: {name}의 filter 에 이 스크립트가 판정하지 못하는 조건({reason})이 있습니다. 결과가 조건에 맞는지 눈으로 확인합니다")
        return None


def field_count(condition):
    """필터 조건에 들어 있는 필드 조건의 수입니다($and, $or, $not 안까지 셉니다)."""
    count = 0
    for key, value in condition.items():
        if key in ("$and", "$or"):
            count += sum(field_count(part) for part in value)
        elif key == "$not":
            count += sum(field_count(part) for part in (value if isinstance(value, list) else [value]))
        else:
            count += 1
    return count


def result_problem(items, name):
    """검색 결과 리스트(Document 에 similarity 를 더한 딕셔너리)의 형식 문제를 글 하나로 돌려줍니다."""
    if not isinstance(items, list):
        return f"{name} 은 리스트여야 합니다"
    for n, item in enumerate(items, start=1):
        problem = doc_problem(item, f"{name} 의 {n}번째 결과")
        if problem:
            return problem
        if not isinstance(item.get("similarity"), (int, float)):
            return f"{name} 의 {n}번째 결과에 similarity(코사인 유사도)가 없습니다"
    return None


def step5():
    """outputs/search_results.json: 미션 A, B, C 검색 결과와 필터 확인."""
    rows = load("search_results.json")
    if rows is None:
        return report(5, "의미 검색과 메타데이터 필터링", ["outputs/search_results.json 이 없습니다"])
    if not isinstance(rows, list) or not rows:
        return report(5, "의미 검색과 메타데이터 필터링", ["search_results.json 은 리스트여야 합니다"])
    problems = []
    counts = {mission: 0 for mission in SEARCH_MINIMUM}
    print("미션 | 질문 | 필터 | 필터 없이 결과 수 | 필터 걸어 결과 수 | 조건에 맞지 않는 결과")
    for n, row in enumerate(rows, start=1):
        if not isinstance(row, dict) or row.get("mission") not in counts or not isinstance(row.get("question"), str) or not isinstance(row.get("filter"), dict):
            problems.append(f'{n}번째 항목은 {{"mission": "A"/"B"/"C", "question": 질문, "filter": 조건, "results", "filtered_results"}} 꼴이어야 합니다')
            continue
        mission, condition = row["mission"], row["filter"]
        issue = result_problem(row.get("results"), f"{n}번째 항목의 results") or result_problem(row.get("filtered_results"), f"{n}번째 항목의 filtered_results")
        if issue:
            problems.append(issue)
            continue
        if not row["results"]:
            problems.append(f"{n}번째 항목에 필터 없이 찾은 결과가 없습니다")
            continue
        fields = field_count(condition)
        if mission == "A" and condition:
            problems.append(f"{n}번째 항목은 미션 A(의미 검색)라 filter 를 {{}} 로 둡니다")
            continue
        if mission == "B" and (fields != 1 or "$and" in condition or "$or" in condition):
            problems.append(f"{n}번째 항목은 미션 B 라 조건 하나만 겁니다. 지금 filter: {json.dumps(condition, ensure_ascii=False)}")
            continue
        if mission == "C" and (fields < 2 or not ("$and" in condition or "$or" in condition)):
            problems.append(f"{n}번째 항목은 미션 C 라 조건 두 개 이상을 $and 나 $or 로 묶습니다. 지금 filter: {json.dumps(condition, ensure_ascii=False)}")
            continue
        wrong = count_outside(row["filtered_results"], condition, f"{n}번째 항목") if condition else 0
        if wrong:
            problems.append(f"{n}번째 항목의 filtered_results 가운데 {wrong}개가 filter 조건에 맞지 않습니다")
        counts[mission] += 1
        print(f"{mission} | {row['question']} | {json.dumps(condition, ensure_ascii=False)} | {len(row['results'])} | {len(row['filtered_results'])} | {'눈으로 확인' if wrong is None else wrong}")
    for mission, minimum in SEARCH_MINIMUM.items():
        if counts[mission] < minimum:
            problems.append(f"미션 {mission} 질문이 {counts[mission]}개입니다. {minimum}개 이상 저장합니다")
    return report(5, "의미 검색과 메타데이터 필터링", problems)


def step6():
    """outputs/answers.json: 질문에서 뽑은 검색어와 필터, 찾은 영화, 추천 답."""
    rows = load("answers.json")
    if rows is None:
        return report(6, "조건 뽑기와 추천 답", ["outputs/answers.json 이 없습니다"])
    if not isinstance(rows, list) or not rows:
        return report(6, "조건 뽑기와 추천 답", ["answers.json 은 리스트여야 합니다"])
    problems = []
    filtered = 0
    print("질문 | 뽑은 검색어 | 필터 | 찾은 영화 수 | 조건에 맞지 않는 영화 | 답에 든 제목")
    for n, row in enumerate(rows, start=1):
        if not isinstance(row, dict) or not isinstance(row.get("question"), str) or not isinstance(row.get("query"), str) or not row["query"].strip() or not isinstance(row.get("filter"), dict) or not isinstance(row.get("answer"), str) or not row["answer"].strip():
            problems.append(f'{n}번째 항목은 {{"question", "query": 검색어, "filter": 조건, "movies": [...], "answer": 답 글}} 꼴이고 검색어와 답이 비어 있지 않아야 합니다')
            continue
        issue = result_problem(row.get("movies"), f"{n}번째 항목의 movies")
        if issue:
            problems.append(issue)
            continue
        wrong = count_outside(row["movies"], row["filter"], f"{n}번째 항목") if row["filter"] else 0
        if wrong:
            problems.append(f"{n}번째 항목의 movies 가운데 {wrong}편이 filter 조건에 맞지 않습니다")
        titles = [m["metadata"]["title"] for m in row["movies"] if normalize(m["metadata"]["title"]) in normalize(row["answer"])]
        if row["movies"] and not titles:
            problems.append(f"{n}번째 항목의 추천 답에 찾은 영화의 제목이 없습니다")
        filtered += bool(row["filter"])
        print(f"{row['question']} | {row['query']} | {json.dumps(row['filter'], ensure_ascii=False)} | {len(row['movies'])} | {'눈으로 확인' if wrong is None else wrong} | {titles}")
    if len(rows) < ANSWER_MINIMUM["questions"]:
        problems.append(f"질문이 {len(rows)}개입니다. README 6단계의 내 선택 기록에 적은 질문 {ANSWER_MINIMUM['questions']}개 이상을 저장합니다")
    if filtered < ANSWER_MINIMUM["filtered"]:
        problems.append(f"필터가 걸린 질문이 {filtered}개입니다. 조건이 들어간 질문 {ANSWER_MINIMUM['filtered']}개 이상을 넣습니다")
    return report(6, "조건 뽑기와 추천 답", problems)


def step7():
    """streamlit_app.py 와 outputs/chat_screen.png: 대화 화면 코드(읽기만)와 화면 캡처."""
    path = HERE / "streamlit_app.py"
    if not path.exists():
        return report(7, "대화 화면", ["streamlit_app.py 가 없습니다"])
    code = path.read_text(encoding="utf-8")
    problems = []
    try:
        tree = ast.parse(code)
    except SyntaxError as error:
        return report(7, "대화 화면", [f"streamlit_app.py 에 문법 오류가 있습니다: {error}"])
    imported = {alias.name for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and node.module == "step6_answer" for alias in node.names}
    if "recommend" not in imported:
        problems.append("streamlit_app.py 가 step6_answer 의 recommend 를 가져와 부르지 않습니다. 화면 코드는 recommend 를 부르기만 합니다")
    for name in ("chat_input", "chat_message", "session_state"):
        if f"st.{name}" not in code:
            problems.append(f"streamlit_app.py 에 st.{name} 이 없습니다. 대화 UI(st.chat_input, st.chat_message, st.session_state)로 만듭니다")
    if "similarity_search" in code or "with_structured_output" in code:
        problems.append("streamlit_app.py 에 검색이나 조건 뽑기 로직이 있습니다. 화면 코드는 recommend 만 부릅니다")
    if NOTICE not in code:
        problems.append("화면 아래 데이터 출처 문구(data/SOURCE.md)가 없습니다")
    screens = [p for p in OUT.glob("chat_screen.*") if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp")]
    if not screens:
        problems.append("outputs/chat_screen.png(대화 화면 캡처)가 없습니다")
    leaks = key_leaks()
    if leaks:
        problems.append(f"API 키처럼 보이는 글이 있는 파일: {leaks}. 키는 8일차 폴더의 .env 에만 둡니다")
    return report(7, "대화 화면", problems)


def record_blocks(text):
    """README.md 에서 기록 칸 묶음을 (절 제목, 칸 줄 목록)으로 돌려줍니다. 묶음은 다음 굵은 글씨 제목, 절 제목, 힌트 접기 앞에서 끝납니다."""
    blocks, section, current = [], "", None
    for line in text.splitlines():
        if line.startswith("#"):
            section = line.lstrip("#").strip()
        if line.strip() in RECORD_TITLES:
            current = []
            blocks.append((section, current))
        elif current is not None and line.startswith(("#", "**", "<details")):
            current = None
        elif current is not None:
            current.append(line)
    return blocks


def empty_fields(text):
    """기록 칸 글에서 값이 빈 칸("- 칸 이름:" 뒤가 빈 줄)을 돌려줍니다. 다음 줄에 더 들여 쓴 글이 있으면 그 칸의 값으로 칩니다."""
    lines = text.splitlines()
    empty = []
    for n, line in enumerate(lines):
        if not re.fullmatch(r"\s*-\s*([^:]{1,40}:)?\s*", line):
            continue
        following = lines[n + 1] if n + 1 < len(lines) else ""
        indent = len(line) - len(line.lstrip())
        if not following.strip() or len(following) - len(following.lstrip()) <= indent:
            empty.append(line)
    return empty


def step8():
    """README.md: 단계마다 적은 내 선택 기록과 8단계 평가 기록에서 비어 있는 칸을 셉니다."""
    path = HERE / "README.md"
    if not path.exists():
        return report(8, "선택 기록과 평가 기록", ["README.md 가 없습니다"])
    blocks = record_blocks(path.read_text(encoding="utf-8"))
    empty = {section: len(empty_fields("\n".join(lines))) for section, lines in blocks}
    total = sum(empty.values())
    print(f"README.md 의 기록 칸 묶음 {len(blocks)}곳, 빈 칸 {total}개")
    if total:
        print(f"빈 칸이 있는 절: {', '.join(section for section, count in empty.items() if count)}")
    problems = []
    if len(blocks) < RECORD_COUNT:
        problems.append(f"README.md 의 기록 칸 묶음이 {len(blocks)}곳입니다. 1~7단계의 내 선택 기록과 8단계의 평가 기록 {RECORD_COUNT}곳을 지우지 않고 채웁니다")
    if total:
        problems.append(f"README.md 의 기록 칸에 빈 칸이 {total}개 있습니다")
    return report(8, "선택 기록과 평가 기록", problems)


STEPS = {1: step1, 2: step2, 3: step3, 4: step4, 5: step5, 6: step6, 7: step7, 8: step8}

if __name__ == "__main__":
    chosen = [int(a) for a in sys.argv[1:] if a.isdigit() and int(a) in STEPS] or list(STEPS)
    passed = 0
    for step in chosen:
        passed += STEPS[step]()
        print()
    print(f"통과 {passed}단계 / 확인한 {len(chosen)}단계")
