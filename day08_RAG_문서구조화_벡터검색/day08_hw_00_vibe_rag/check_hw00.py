"""8일차 과제 HW00 확인 스크립트: 단계마다 저장한 파일이 약속한 형식인지, 평가 문항의 정답 쪽을 찾았는지 봅니다.

이 폴더(day08_hw_00_vibe_rag)의 터미널에서 실행합니다. 이 파일은 고치지 않습니다.
  uv run python check_hw00.py      모든 단계를 확인합니다
  uv run python check_hw00.py 3    3단계만 확인합니다(1~7)

API 를 부르거나 데이터베이스에 접속하지 않고 outputs/ 의 파일과 README.md 만 읽습니다. 7단계는 README.md 의 "내 선택 기록", "평가 기록" 칸에서 빈 칸을 셉니다(칸 이름 다음 줄에 들여 쓴 글은 그 칸의 값으로 칩니다).
- 정답 청크: 정답 쪽에서 나왔고 정답 낱말이 든 청크입니다.
- 정답 청크 순위: 검색 결과에서 정답 청크가 처음 나오는 위치(1부터)입니다. 없으면 "없음"입니다.
- 순위가 낮거나 "없음"이어도 형식이 맞으면 통과입니다. 순위는 내 선택을 비교하는 숫자입니다.
- 5단계는 필터를 걸어 찾은 결과(filtered_results)가 모두 filter 조건에 맞는지도 봅니다. 판정하지 못하는 조건은 눈으로 확인하라고 안내합니다.
"""

import json
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "outputs"
CHECKS = json.loads((HERE / "data" / "checks.json").read_text(encoding="utf-8"))
PAGES = json.loads((HERE / "data" / "pages.json").read_text(encoding="utf-8"))
ORIGINAL_PAGES = set(PAGES.values())  # 원본 쪽 번호 20~42
SECTIONS = json.loads((HERE / "data" / "sections.json").read_text(encoding="utf-8"))  # 절 이름: [처음 쪽, 마지막 쪽]
RECORD_TITLES = ("**내 선택 기록**", "**평가 기록**")  # README.md 에서 학생이 채우는 기록 칸 묶음의 제목
RECORD_COUNT = 7  # 1~6단계의 내 선택 기록 6곳과 7단계의 평가 기록 1곳


def normalize(text):
    """띄어쓰기를 지우고 영문을 소문자로 바꿉니다(8일차 폴더 utils/score_checks.py 와 같은 방식)."""
    return "".join(unicodedata.normalize("NFKC", str(text)).split()).casefold()


def contains(text, word):
    """text 에 word 가 들어 있으면 True 입니다."""
    return normalize(word) in normalize(text)


def load(name):
    """outputs/ 의 JSON 파일을 읽습니다. 파일이 없으면 None 입니다."""
    path = OUT / name
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def doc_problems(items, name):
    """Document 목록({"page_content", "metadata": {"page", "section"}})의 형식 문제를 글 목록으로 돌려줍니다."""
    if not isinstance(items, list) or not items:
        return [f"{name} 은 Document 를 하나 이상 담은 리스트여야 합니다"]
    problems = []
    for n, item in enumerate(items, start=1):
        if not isinstance(item, dict) or not isinstance(item.get("page_content"), str) or not isinstance(item.get("metadata"), dict):
            problems.append(f"{name} 의 {n}번째 항목에 page_content(글)와 metadata(딕셔너리)가 없습니다")
            break
        page = item["metadata"].get("page")
        if not isinstance(page, int) or page not in ORIGINAL_PAGES:
            problems.append(f"{name} 의 {n}번째 항목의 metadata page 가 {page!r} 입니다. 원본 쪽 번호(20~42)를 정수로 넣습니다(data/pages.json)")
            break
        section = item["metadata"].get("section")
        if section != section_of(page):
            problems.append(f"{name} 의 {n}번째 항목(원본 {page}쪽)의 metadata section 이 {section!r} 입니다. data/sections.json 의 쪽 범위로 \"{section_of(page)}\" 을 넣습니다")
            break
    return problems


def page_of(item):
    """Document 딕셔너리의 원본 쪽 번호입니다."""
    return item["metadata"]["page"]


def report(step, title, problems):
    """단계 결과를 한 줄로 출력하고 통과 여부를 돌려줍니다."""
    if problems:
        print(f"[{step}단계 {title}] 아직: {problems[0]}")
        return False
    print(f"[{step}단계 {title}] 통과")
    return True


def step1():
    """outputs/elements.json: 문서 파싱 결과."""
    elements = load("elements.json")
    if elements is None:
        return report(1, "문서 파싱", ["outputs/elements.json 이 없습니다"])
    problems = doc_problems(elements, "elements.json")
    if not problems:
        covered = {page_of(e) for e in elements}
        missing = sorted(ORIGINAL_PAGES - covered)
        if missing:
            problems.append(f"원본 쪽 {missing} 에서 나온 항목이 없습니다")
        categories = {}
        for e in elements:
            name = e["metadata"].get("category", "-")
            categories[name] = categories.get(name, 0) + 1
        print(f"항목 {len(elements)}개, 원본 쪽 {len(covered)}개, 종류별 개수 {categories}")
    return report(1, "문서 파싱", problems)


def step2():
    """outputs/chunks.json: 청크 나누기 결과."""
    chunks = load("chunks.json")
    if chunks is None:
        return report(2, "청크 나누기", ["outputs/chunks.json 이 없습니다"])
    problems = doc_problems(chunks, "chunks.json")
    if not problems:
        sizes = [len(c["page_content"]) for c in chunks]
        print(f"청크 {len(chunks)}개, 글자 수 가장 짧은 것 {min(sizes)}, 평균 {sum(sizes) // len(sizes)}, 가장 긴 것 {max(sizes)}")
        print("문항 | 정답 낱말 | 정답 쪽 | 정답 청크 수(정답 쪽에서 나왔고 정답 낱말이 든 청크)")
        for n, check in enumerate(CHECKS, start=1):
            found = [c for c in chunks if page_of(c) == check["answer_page"] and contains(c["page_content"], check["answer_word"])]
            print(f"{n} | {check['answer_word']} | {check['answer_page']} | {len(found)}")
    return report(2, "청크 나누기", problems)


def step3():
    """outputs/embedding_check.json: 임베딩 모델과 벡터 차원."""
    info = load("embedding_check.json")
    if info is None:
        return report(3, "임베딩", ["outputs/embedding_check.json 이 없습니다"])
    problems = []
    if not isinstance(info, dict) or not isinstance(info.get("model"), str) or not isinstance(info.get("dim"), int) or info["dim"] <= 0:
        problems.append('embedding_check.json 은 {"model": 모델 이름, "dim": 벡터 차원 수} 꼴이어야 합니다')
    else:
        print(f"모델 {info['model']}, 벡터 차원 {info['dim']}")
    return report(3, "임베딩", problems)


def step4():
    """outputs/store_info.json: 벡터 DB 적재 결과."""
    info = load("store_info.json")
    if info is None:
        return report(4, "적재", ["outputs/store_info.json 이 없습니다"])
    problems = []
    if not isinstance(info, dict) or not isinstance(info.get("db"), str) or not isinstance(info.get("name"), str) or not isinstance(info.get("count"), int):
        problems.append('store_info.json 은 {"db": 벡터 DB, "name": 컬렉션이나 테이블 이름, "count": 적재한 청크 수} 꼴이어야 합니다')
    else:
        chunks = load("chunks.json")
        expected = len(chunks) if isinstance(chunks, list) else None
        print(f"벡터 DB {info['db']}, 이름 {info['name']}, 적재한 청크 {info['count']}개, chunks.json 의 청크 {expected}개")
        if expected is not None and info["count"] != expected:
            problems.append(f"적재한 청크 수({info['count']})가 chunks.json 의 청크 수({expected})와 다릅니다. 같은 청크가 두 번 들어갔거나 빠졌는지 봅니다")
    return report(4, "적재", problems)


def matched(items):
    """평가 문항 순서대로 같은 질문의 항목을 찾아 돌려줍니다. 없는 문항은 None 입니다."""
    by_question = {normalize(item.get("question", "")): item for item in items if isinstance(item, dict)}
    return [by_question.get(normalize(check["question"])) for check in CHECKS]


def section_of(page):
    """원본 쪽 번호가 든 절 이름입니다(data/sections.json 의 쪽 범위)."""
    return next((name for name, (first, last) in SECTIONS.items() if first <= page <= last), None)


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


def answer_rank(docs, check):
    """정답 청크가 처음 나오는 순위(1부터)입니다. 없으면 None 입니다."""
    return next((k for k, d in enumerate(docs, start=1) if page_of(d) == check["answer_page"] and contains(d["page_content"], check["answer_word"])), None)


def step5():
    """outputs/search_results.json: 평가 문항 5개를 필터 없이, 필터를 걸어 검색한 결과와 정답 청크 순위."""
    results = load("search_results.json")
    if results is None:
        return report(5, "검색과 메타데이터 필터링", ["outputs/search_results.json 이 없습니다"])
    if not isinstance(results, list):
        return report(5, "검색과 메타데이터 필터링", ["search_results.json 은 리스트여야 합니다"])
    problems = []
    rows = matched(results)
    print("문항 | 정답 쪽 | 필터 없이 순위 | 필터 | 필터 걸어 순위 | 조건에 맞지 않는 결과 | 필터 결과의 쪽")
    plain_hits, filtered_hits = 0, 0
    for n, (check, row) in enumerate(zip(CHECKS, rows), start=1):
        if row is None:
            problems.append(f"평가 문항 {n}의 질문이 search_results.json 에 없습니다. data/checks.json 의 질문을 그대로 씁니다")
            continue
        docs, condition, filtered = row.get("results"), row.get("filter"), row.get("filtered_results")
        doc_issue = doc_problems(docs, f"문항 {n}의 results") + doc_problems(filtered, f"문항 {n}의 filtered_results")
        if not isinstance(condition, dict) or not condition:
            doc_issue.append(f"문항 {n}에 filter(벡터 DB 에 넘긴 조건, 예: {{\"section\": \"고용지원\"}})가 없습니다")
        if doc_issue:
            problems.extend(doc_issue)
            continue
        outside = count_outside(filtered, condition, f"문항 {n}")
        if outside:
            problems.append(f"문항 {n}의 filtered_results 가운데 {outside}개가 filter 조건에 맞지 않습니다")
        plain, narrowed = answer_rank(docs, check), answer_rank(filtered, check)
        plain_hits += plain is not None
        filtered_hits += narrowed is not None
        pages = ", ".join(str(page_of(d)) for d in filtered)
        print(f"{n} | {check['answer_page']} | {plain or '없음'} | {json.dumps(condition, ensure_ascii=False)} | {narrowed or '없음'} | {'눈으로 확인' if outside is None else outside} | {pages}")
    print(f"정답 청크가 든 문항: 필터 없이 {plain_hits}개, 필터를 걸어 {filtered_hits}개 / {len(CHECKS)}개")
    return report(5, "검색과 메타데이터 필터링", problems)


def step6():
    """outputs/answers.json: 평가 문항 5개의 답과 근거 쪽."""
    answers = load("answers.json")
    if answers is None:
        return report(6, "근거가 붙은 답", ["outputs/answers.json 이 없습니다"])
    if not isinstance(answers, list):
        return report(6, "근거가 붙은 답", ["answers.json 은 리스트여야 합니다"])
    problems = []
    rows = matched(answers)
    print("문항 | 정답 낱말 | 답에 정답 낱말 | 정답 쪽 | 답에 붙은 쪽")
    hits = 0
    for n, (check, row) in enumerate(zip(CHECKS, rows), start=1):
        if row is None:
            problems.append(f"평가 문항 {n}의 질문이 answers.json 에 없습니다. data/checks.json 의 질문을 그대로 씁니다")
            continue
        if not isinstance(row.get("answer"), str) or not isinstance(row.get("pages"), list):
            problems.append(f'문항 {n}은 {{"question", "answer": 답 글, "pages": [원본 쪽 번호]}} 꼴이어야 합니다')
            continue
        hit = contains(row["answer"], check["answer_word"])
        hits += hit
        print(f"{n} | {check['answer_word']} | {'있음' if hit else '없음'} | {check['answer_page']} | {row['pages']}")
    print(f"답에 정답 낱말이 든 문항 {hits}개 / {len(CHECKS)}개")
    return report(6, "근거가 붙은 답", problems)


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


def step7():
    """README.md: 단계마다 적은 내 선택 기록과 7단계 평가 기록에서 비어 있는 칸을 셉니다."""
    path = HERE / "README.md"
    if not path.exists():
        return report(7, "선택 기록과 평가 기록", ["README.md 가 없습니다"])
    blocks = record_blocks(path.read_text(encoding="utf-8"))
    empty = {section: len(empty_fields("\n".join(lines))) for section, lines in blocks}
    total = sum(empty.values())
    print(f"README.md 의 기록 칸 묶음 {len(blocks)}곳, 빈 칸 {total}개")
    if total:
        print(f"빈 칸이 있는 절: {', '.join(section for section, count in empty.items() if count)}")
    problems = []
    if len(blocks) < RECORD_COUNT:
        problems.append(f"README.md 의 기록 칸 묶음이 {len(blocks)}곳입니다. 1~6단계의 내 선택 기록과 7단계의 평가 기록 {RECORD_COUNT}곳을 지우지 않고 채웁니다")
    if total:
        problems.append(f"README.md 의 기록 칸에 빈 칸이 {total}개 있습니다")
    return report(7, "선택 기록과 평가 기록", problems)


STEPS = {1: step1, 2: step2, 3: step3, 4: step4, 5: step5, 6: step6, 7: step7}

if __name__ == "__main__":
    chosen = [int(a) for a in sys.argv[1:] if a.isdigit() and int(a) in STEPS] or list(STEPS)
    passed = 0
    for step in chosen:
        passed += STEPS[step]()
        print()
    print(f"통과 {passed}단계 / 확인한 {len(chosen)}단계")
