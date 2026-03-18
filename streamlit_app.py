import streamlit as st

st.title("🎈 Streamlit 기본 요소들")

# 텍스트 요소
st.header("📝 텍스트 요소")
st.subheader("제목과 텍스트")
st.write("이것은 기본 텍스트입니다.")
st.markdown("**마크다운** 형식도 지원합니다. _이탤릭_, `코드` 등")

# 메트릭 표시
st.metric("온도", "25°C", "1.2°C")

# 입력 위젯
st.header("🎛️ 입력 위젯")

col1, col2 = st.columns(2)

with col1:
    st.subheader("텍스트 입력")
    name = st.text_input("이름을 입력하세요", "사용자")
    st.write(f"안녕하세요, {name}님!")
    
    st.subheader("숫자 입력")
    age = st.number_input("나이를 입력하세요", min_value=0, max_value=120, value=25)
    
    st.subheader("슬라이더")
    volume = st.slider("음량 조절", 0, 100, 50)

with col2:
    st.subheader("선택 박스")
    option = st.selectbox("선택하세요", ["옵션 1", "옵션 2", "옵션 3"])
    
    st.subheader("다중 선택")
    multi = st.multiselect("여러 개를 선택하세요", ["A", "B", "C", "D"])
    
    st.subheader("라디오 버튼")
    radio = st.radio("하나를 선택하세요", ["첫 번째", "두 번째", "세 번째"])

# 버튼과 체크박스
st.header("🔘 상호작용 요소")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("클릭하세요!", use_container_width=True):
        st.success("버튼이 눌렸습니다!")

with col2:
    if st.checkbox("동의합니다"):
        st.info("동의해주셨습니다.")

with col3:
    if st.toggle("토글 활성화"):
        st.warning("토글이 켜졌습니다!")

# 상태 메시지
st.header("💬 상태 메시지")

st.success("성공 메시지 예시")
st.error("오류 메시지 예시")
st.warning("경고 메시지 예시")
st.info("정보 메시지 예시")

# 확장 가능한 섹션
st.header("📦 확장 섹션")

with st.expander("더 보기"):
    st.write("이것은 숨겨진 콘텐츠입니다.")
    st.code("""
import streamlit as st
st.write("Hello World!")
    """, language="python")

# 구분선
st.divider()

st.write("✨ Streamlit으로 멋진 앱을 만들어보세요!")
