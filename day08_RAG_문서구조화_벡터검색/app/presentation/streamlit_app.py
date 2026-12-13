"""Streamlit 검색 화면: 질문과 가까운 청크를 쪽 번호, 유사도와 함께 보여 주고, 원하면 Solar 로 근거 번호가 붙은 답을 만듭니다.

제도를 고르면 메타데이터 필터링으로 그 제도의 청크 안에서만 찾습니다.

8일차 폴더에서 실행합니다: uv run python -m streamlit run app/presentation/streamlit_app.py
"""

import streamlit as st

from app.application import search_service


@st.cache_resource  # 앱이 켜져 있는 동안 한 번만 만들고 다시 써서 Supabase 연결 수를 줄입니다
def connect():
    """Supabase 연결(store)과 Solar 채팅 모델을 한 번만 만듭니다."""
    return search_service.connect()


st.title("PDF 검색")
st.caption(f"검색 대상: {search_service.PDF_PATH}")

with st.form("search"):
    question = st.text_input("질문",
                             placeholder="예: 선택근무는 어떤 업무에 쓰기 좋나요?")  # 입력 칸이 비어 있을 때 흐리게 보이는 예시
    k = st.slider("찾을 청크 수(상위 k)",
                  min_value=1,                 # 고를 수 있는 가장 작은 값
                  max_value=5,                 # 고를 수 있는 가장 큰 값
                  value=search_service.TOP_K)  # 처음 값
    topic = st.selectbox("제도 고르기",
                         ["전체"] + search_service.TOPIC_NAMES)  # 고를 수 있는 값 목록
    st.caption("메타데이터 필터링: 고른 제도의 청크 안에서만 찾습니다. 전체를 고르면 거르지 않습니다.")
    with_answer = st.checkbox("Solar 로 근거 번호가 붙은 답 만들기")
    submitted = st.form_submit_button("검색")  # 버튼을 누를 때만 검색합니다

if submitted and question:
    store, llm = connect()
    if topic == "전체":
        topic = None

    with st.spinner("검색하고 있습니다"):
        hits = search_service.search(store, question, k, topic)

    if with_answer:
        with st.spinner("답을 만들고 있습니다"):
            result = search_service.answer(llm, question, hits)
        st.subheader("답")
        st.write(result.text)
        st.caption(f"근거 쪽: {result.pages}")

    st.subheader("검색 결과")
    for n, hit in enumerate(hits, start=1):
        with st.expander(f"[근거 {n}] {hit.source} {hit.page}쪽 {hit.topic or ''} | 유사도 {hit.similarity:.3f}",
                         expanded=True):  # 처음부터 펼쳐서 보여 줍니다
            st.text(hit.text)
