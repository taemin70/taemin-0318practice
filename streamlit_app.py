import streamlit as st

# 페이지 설정
st.set_page_config(page_title="프로필 작성", page_icon="📝", layout="centered")

st.markdown("""
<div style='text-align: center; padding: 40px 0;'>
    <h1>📝 프로필 작성</h1>
    <p style='font-size: 16px; color: #666;'>당신의 정보를 입력해주세요</p>
</div>
""", unsafe_allow_html=True)

st.divider()

# 입력 폼
with st.form("profile_form"):
    st.subheader("기본 정보")
    
    # 이름 입력
    name = st.text_input("이름 *", placeholder="예: 태민")
    
    # 나이 입력
    age = st.number_input("나이 *", min_value=1, max_value=120, value=25)
    
    # 특이사항 입력
    st.subheader("특이사항")
    speciality = st.text_area(
        "특이사항을 자유롭게 적어주세요 *",
        placeholder="예: 개발에 관심이 많으며, Streamlit을 활용한 데이터 시각화를 좋아합니다.",
        height=150
    )
    
    # 제출 버튼
    submitted = st.form_submit_button("제출", use_container_width=True)

st.divider()

# 제출 후 결과 표시
if submitted:
    # 유효성 검사
    if not name.strip():
        st.error("❌ 이름을 입력해주세요!")
    elif not speciality.strip():
        st.error("❌ 특이사항을 입력해주세요!")
    else:
        st.success("✅ 프로필이 저장되었습니다!")
        
        st.markdown("""
        <div style='padding: 20px; background-color: #f0f2f6; border-radius: 10px;'>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**이름**")
            st.markdown(f"### {name}")
        
        with col2:
            st.markdown("**나이**")
            st.markdown(f"### {age}세")
        
        st.markdown("**특이사항**")
        st.info(speciality)
        
        st.markdown("</div>", unsafe_allow_html=True)
