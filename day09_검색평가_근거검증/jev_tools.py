"""9일차 빠른 확인 도구: Jev 로 검색 성능과 답변 정확도를 예일 확률로 받습니다.

Jev 는 6일차에 배운 의사결정 모델입니다. 예 아니오 질문(Noul)에 예일 확률(0~1)을 돌려줍니다.
- 검색 성능: [검색된 문서] 안에 [정답 답변]의 내용이 들어 있는지 묻습니다. 문서 밖 질문(in_doc 이 False)은 찾을 문서가 없으므로 묻지 않고 비워 둡니다(NaN).
- 답변 정확도: [답]이 [정답 답변]과 같은 사실을 말하는지 묻습니다. 문서 밖 질문은 정답 답변이 확인 불가 문장입니다.
Jev 는 Timely Router 키(TIMELY_API_KEY)로 부릅니다.
"""

import os

import pandas as pd
from langchain_typesafe import Noul, TypeSafeClassifier

from db_tools import load_env

RETRIEVAL_QUESTION = {"검색 성능": Noul(instructions="[검색된 문서] 안에 [정답 답변]의 내용이 들어 있는가?")}
ANSWER_QUESTION = {"답변 정확도": Noul(instructions="[답]이 [정답 답변]과 같은 사실을 말하는가?")}


def make_jev():
    """.env 의 TIMELY_API_KEY 로 Jev 를 부르는 TypeSafeClassifier 를 만듭니다."""
    load_env()  # 9일차 폴더와 그 위 폴더의 .env 를 읽습니다
    return TypeSafeClassifier(model="jev",
                              api_key=os.getenv("TIMELY_API_KEY"),
                              base_url="https://api.timelyrouter.ai")


def retrieval_state(golden, docs):
    """검색 성능 질문에 보낼 글: 정답 답변과 검색된 문서."""
    found = "\n\n".join(doc.page_content for doc in docs)
    return f"[정답 답변]\n{golden['expected_output']}\n\n[검색된 문서]\n{found}"


def answer_state(golden, answer):
    """답변 정확도 질문에 보낼 글: 정답 답변과 RAG 의 답."""
    return f"[정답 답변]\n{golden['expected_output']}\n\n[답]\n{answer}"


def jev_check(goldens, answers, docs_list, jev=None):
    """문항마다 검색 성능과 답변 정확도를 Jev 에 한꺼번에(batch) 물어 (문항, 검색 성능, 답변 정확도) 표로 돌려줍니다."""
    jev = jev or make_jev()
    inside = [golden for golden in goldens if golden.get("in_doc", True)]
    inputs = [{"state": retrieval_state(golden, docs), "questions": RETRIEVAL_QUESTION}
              for golden, docs in zip(goldens, docs_list) if golden.get("in_doc", True)]
    inputs += [{"state": answer_state(golden, answer), "questions": ANSWER_QUESTION}
               for golden, answer in zip(goldens, answers)]
    responses = jev.batch(inputs, config={"max_concurrency": 5})  # 동시에 최대 5건씩 보냅니다

    retrieval = {golden["id"]: response.nouls["검색 성능"].noul for golden, response in zip(inside, responses)}
    rows = []
    for golden, response in zip(goldens, responses[len(inside):]):
        rows.append({"문항": golden["id"],
                     "검색 성능": retrieval.get(golden["id"], float("nan")),  # 문서 밖 질문은 비워 둡니다
                     "답변 정확도": response.nouls["답변 정확도"].noul})
    return pd.DataFrame(rows)
