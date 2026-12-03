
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

# 메뉴 이름과 사진 주소 저장
menus = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
}

# 각 메뉴의 하트 수 저장
if "likes" not in st.session_state:
    st.session_state.likes = {
        menu: 0 for menu in menus
    }

st.divider()

# 메뉴별 사진, 이름, 하트 버튼 표시
for i, (menu, image_url) in enumerate(menus.items()):

    # 사진, 메뉴 이름, 하트 버튼을 나란히 배치
    col1, col2, col3 = st.columns([1, 3, 1])

    with col1:
        # 메뉴 사진 표시
        st.image(image_url, width=80)

    with col2:
        # 메뉴 이름 표시
        st.write(f"**{menu}**")

    with col3:
        # 하트 버튼을 누르면 하트 수 증가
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
