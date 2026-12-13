"""화면 층: Streamlit 검색 화면. 벡터 DB 를 만들고, 제도를 골라 검색하고, 근거 번호가 붙은 답을 봅니다.

종합실습01 폴더에서 실행합니다: uv run python -m streamlit run app/main.py
"""

import streamlit as st

from app.core.config import PDF_PATH, TABLE_NAME, TOP_K, TOPIC_NAMES
from app.services.indexing import build_vector_db
from app.services.search import answer, connect, search


@st.cache_resource  # 앱이 켜져 있는 동안 한 번만 만들고 다시 씁니다
def connect_once():
    """검색에 쓸 store 와 Solar 채팅 모델을 한 번만 만듭니다."""
    return connect()


st.title("PDF 검색")
st.caption(f"검색 대상: {PDF_PATH.name}")

with st.sidebar:
    st.header("벡터 DB")
    if st.button("벡터 DB 만들기"):
        with st.spinner("PDF 를 청크로 나눠 적재하고 있습니다"):
            chunks = build_vector_db()
        st.success(f"청크 {len(chunks)}개를 {TABLE_NAME} 테이블에 적재했습니다")

    st.header("검색 설정")
    topic = st.selectbox("제도 고르기",
                         ["전체"] + TOPIC_NAMES)  # 고를 수 있는 값 목록
    st.caption("고른 제도의 청크 안에서만 찾습니다. 전체를 고르면 거르지 않습니다.")
    with_answer = st.toggle("근거가 붙은 답 만들기")

question = st.text_input("질문",
                         placeholder="예: 선택근무에서 의무적으로 일해야 하는 시간대는 무엇인가요?")  # 입력 칸이 비어 있을 때 흐리게 보이는 예시

if question:
    store, llm = connect_once()
    if topic == "전체":
        topic = None

    with st.spinner("검색하고 있습니다"):
        results = search(store, question, TOP_K, topic)

    if with_answer:
        with st.spinner("답을 만들고 있습니다"):
            reply = answer(llm, question, results)
        st.subheader("답")
        st.write(reply)

    st.subheader("검색 결과")
    for n, (doc, similarity) in enumerate(results, start=1):
        st.markdown(f"**[근거 {n}]** {doc.metadata['page']}쪽 | {doc.metadata['topic']} | 유사도 {similarity:.3f}")
        st.text(doc.page_content)  # 청크 글(최대 300자)
