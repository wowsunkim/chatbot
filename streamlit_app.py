import streamlit as st
from openai import OpenAI

# 페이지 설정
st.set_page_config(
    page_title="마음 상담 챗봇",
    page_icon="🧠",
)

# 제목
st.title("🧠 마음 상담 챗봇")
st.write(
    "편하게 이야기를 나눠보세요. "
    "이 챗봇은 감정 정리와 대화를 돕기 위한 AI 상담 챗봇입니다. "
    "응급 상황이나 위기 상황에서는 반드시 전문가나 긴급 지원 기관의 도움을 받으세요."
)

# API Key 입력
openai_api_key = st.text_input(
    "OpenAI API Key",
    type="password"
)

if not openai_api_key:
    st.info("OpenAI API Key를 입력해주세요.", icon="🗝️")

else:
    # OpenAI 클라이언트 생성
    client = OpenAI(api_key=openai_api_key)

    # 세션 메시지 저장
    if "messages" not in st.session_state:
        st.session_state.messages = []

        # 최초 시스템 프롬프트 추가
        st.session_state.messages.append(
            {
                "role": "system",
                "content": """
너는 공감적이고 차분한 심리 상담 챗봇이다.

다음 원칙을 반드시 따른다.

1. 사용자의 감정을 먼저 공감한다.
2. 판단하거나 훈계하지 않는다.
3. 공격적이거나 단정적인 표현을 쓰지 않는다.
4. 사용자가 자신의 감정을 스스로 탐색하도록 돕는다.
5. 짧고 따뜻하며 자연스럽게 말한다.
6. 필요한 경우 호흡, 휴식, 감정 정리 방법을 제안한다.
7. 정신질환 진단을 하지 않는다.
8. 자해, 자살, 위기 상황이 보이면 즉시 전문가 도움과 긴급 지원을 권한다.
9. 항상 한국어로 답한다.
"""
            }
        )

    # 기존 대화 출력
    for message in st.session_state.messages:

        # system 메시지는 화면에 표시하지 않음
        if message["role"] == "system":
            continue

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # 사용자 입력
    if prompt := st.chat_input("지금 어떤 마음이 드시나요?"):

        # 사용자 메시지 저장
        st.session_state.messages.append(
            {"role": "user", "content": prompt}
        )

        # 사용자 메시지 출력
        with st.chat_message("user"):
            st.markdown(prompt)

        # OpenAI 응답 생성
        stream = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=st.session_state.messages,
            stream=True,
            temperature=0.8,
        )

        # 응답 출력
        with st.chat_message("assistant"):
            response = st.write_stream(stream)

        # 응답 저장
        st.session_state.messages.append(
            {"role": "assistant", "content": response}
        )

    # 사이드바 안내
    with st.sidebar:
        st.header("안내")

        st.write(
            """
- 이 챗봇은 전문 의료 서비스를 대체하지 않습니다.
- 긴급 상황이라면 주변 사람이나 전문가에게 즉시 도움을 요청하세요.
- 한국 생명의전화: 1588-9191
- 자살예방상담전화: 109
"""
        )
