
import streamlit as st

# 페이지 기본 설정
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# 앱 제목
st.title("💗 두근두근 급식실")
st.subheader("12월 3일 (목) 점심 메뉴 🍚")

st.write("오늘의 급식 메뉴에 하트를 눌러 주세요!")

# 급식 메뉴 목록
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# 각 메뉴의 하트 수를 저장하는 공간
if "likes" not in st.session_state:
    st.session_state.likes = {menu: 0 for menu in menus}

# 메뉴마다 한 줄씩 표시
st.divider()

for i, menu in enumerate(menus):

    # 메뉴 이름과 하트 버튼을 나란히 배치
    col1, col2 = st.columns([4, 1])

    with col1:
        st.write(f"🍽️ **{menu}**")

    with col2:
        # 버튼을 누르면 해당 메뉴의 하트 수 증가
        if st.button(
            f"❤️ {st.session_state.likes[menu]}",
            key=f"like_{i}",
            use_container_width=True
        ):
            st.session_state.likes[menu] += 1
            st.rerun()

    st.divider()

# 전체 하트 수 계산
total_likes = sum(st.session_state.likes.values())

# 전체 하트 수 표시
st.subheader(f"💖 전체 하트 수: {total_likes}")

st.caption("여러분이 가장 좋아하는 급식 메뉴는 무엇인가요?")
