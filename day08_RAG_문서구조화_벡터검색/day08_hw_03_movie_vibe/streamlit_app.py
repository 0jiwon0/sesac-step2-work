"""Streamlit 대화 화면 기본 예시: 질문을 대화로 받아 말풍선으로 보입니다.

이 폴더에서 실행합니다: uv run python -m streamlit run streamlit_app.py
"""

import streamlit as st

NOTICE = "This product uses the TMDB API but is not endorsed or certified by TMDB."


def make_reply(question):
    """질문 하나에 대한 답 글을 돌려줍니다."""
    # TODO: 여기서 내가 만든 추천 함수를 불러 추천 답을 만듭니다(6단계에서 만든 함수)
    return "아직 추천 함수를 연결하지 않았습니다. 6단계에서 만든 추천 함수를 이 화면에 연결하면 여기에 추천 답이 보입니다."


st.set_page_config(page_title="2026 영화 찾기",   # 브라우저 탭에 보이는 제목
                   page_icon=":material/movie:")  # 브라우저 탭에 보이는 아이콘
st.title("2026 개봉 영화 찾기")

if "messages" not in st.session_state:
    st.session_state.messages = []  # 대화 기록: {"role": "user" 또는 "assistant", "content": 글}

with st.chat_message("assistant"):  # 말풍선을 쓰는 쪽(assistant 는 답, user 는 질문)
    st.markdown("보고 싶은 영화의 이야기와 조건을 말해 주시면 2026년 개봉작에서 찾아 드립니다.")

for message in st.session_state.messages:  # 화면이 다시 그려질 때 지난 대화를 다시 보입니다
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("예: 봄에 개봉한 로맨스 영화 추천해 줘")  # 입력 칸에 흐리게 보이는 안내 글
if question:
    reply = make_reply(question)
    with st.chat_message("user"):
        st.markdown(question)
    with st.chat_message("assistant"):
        st.markdown(reply)
    st.session_state.messages.append({"role": "user", "content": question})
    st.session_state.messages.append({"role": "assistant", "content": reply})

st.divider()
st.caption(f"데이터 출처: TMDB. {NOTICE}")
