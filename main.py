
import streamlit as st
import streamlit.components.v1 as components
import random

# =====================================
# 1. 페이지 기본 설정
# =====================================

st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🎄",
    layout="centered"
)

# =====================================
# 2. 크리스마스 배경 디자인
# =====================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        160deg,
        #102d27,
        #174b3d,
        #102d27
    );
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

/* 앱 제목 */
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 900;
    color: #ffe6a7;
    text-shadow: 0 0 15px #ffcc66;
    margin-bottom: 10px;
}

/* 메뉴 이름 */
.menu-name {
    font-size: 17px;
    font-weight: bold;
    padding-top: 20px;
}

/* 베스트 메뉴 영역 */
.best-title {
    text-align: center;
    color: #ffe6a7;
    font-size: 27px;
    font-weight: 900;
    text-shadow: 0 0 12px #ffcc66;
    margin-top: 15px;
    margin-bottom: 20px;
}

/* 베스트 메뉴 사진 */
.best-image-caption {
    text-align: center;
    font-size: 15px;
    color: #ffe6a7;
    font-weight: bold;
    margin-top: 8px;
    margin-bottom: 12px;
}

/* 하트 애니메이션 */
.heart-popup {
    position: fixed;
    top: 45%;
    left: 50%;
    transform: translate(-50%, -50%);
    font-size: 100px;
    z-index: 999999;
    pointer-events: none;
    animation: heartPop 1.1s ease-out forwards;
    filter: drop-shadow(0 0 25px #ff5c9d);
}

@keyframes heartPop {
    0% {
        opacity: 0;
        transform: translate(-50%, -50%) scale(0.1);
    }
    30% {
        opacity: 1;
        transform: translate(-50%, -50%) scale(1.5);
    }
    60% {
        transform: translate(-50%, -50%) scale(0.9);
    }
    100% {
        opacity: 0;
        transform: translate(-50%, -50%) scale(2.2);
    }
}

/* 눈 결정 파티클 */
.snowflake {
    position: fixed;
    top: -60px;
    z-index: 99999;
    pointer-events: none;
    color: #ffffff;
    text-shadow:
        0 0 5px #bdeaff,
        0 0 12px #ffffff,
        0 0 20px #9bdcff;
    animation: snowfall linear infinite;
    user-select: none;
}

@keyframes snowfall {
    0% {
        transform: translate3d(0, -5vh, 0) rotate(0deg);
        opacity: 0;
    }
    10% {
        opacity: 0.95;
    }
    85% {
        opacity: 0.9;
    }
    100% {
        transform: translate3d(var(--drift), 110vh, 0)
                   rotate(360deg);
        opacity: 0;
    }
}

/* 하트 버튼 */
.stButton > button {
    border-radius: 15px;
    border: 1px solid #ffb6c1;
    background: #b52242;
    color: white;
    font-weight: bold;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #e83e66;
    border-color: white;
    transform: scale(1.05);
}

hr {
    border-color: rgba(255,255,255,0.2);
}

</style>
""", unsafe_allow_html=True)


# =====================================
# 3. 메뉴와 사진 주소
# =====================================

menus = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
}


# =====================================
# 4. 파티클 켜기 / 끄기
# =====================================

# 오른쪽 위에 작은 체크박스 배치
left, right = st.columns([5, 1])

with right:
    snow_off = st.checkbox(
        "눈 끄기",
        value=False,
        key="snow_off"
    )

# 눈 효과가 켜져 있을 때만 실행
if not snow_off:

    # 다양한 크기와 속도의 눈 결정 만들기
    snow_html = ""

    snow_symbols = ["❄", "❅", "❆", "✧"]

    for i in range(35):

        left_position = random.randint(0, 100)
        size = random.randint(15, 35)
        duration = random.randint(7, 18)
        delay = random.randint(-18, 0)
        drift = random.randint(-100, 100)

        symbol = random.choice(snow_symbols)

        snow_html += f"""
        <span class="snowflake"
            style="
                left: {left_position}%;
                font-size: {size}px;
                animation-duration: {duration}s;
                animation-delay: {delay}s;
                --drift: {drift}px;
            ">
            {symbol}
        </span>
        """

    st.markdown(
        snow_html,
        unsafe_allow_html=True
    )


# =====================================
# 5. 앱 제목
# =====================================

st.markdown(
    '<div class="main-title">🎄 두근두근 급식실 💗</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<p style="text-align:center;">'
    '12월 3일 (목) 점심 메뉴 🍚'
    '</p>',
    unsafe_allow_html=True
)

st.write("")


# =====================================
# 6. 크리스마스 배경음악
# =====================================

st.markdown("### 🎵 크리스마스 음악")

volume = st.slider(
    "🔊 배경음악 음량",
    min_value=0,
    max_value=100,
    value=15
)

# 직접 만든 크리스마스풍 멜로디
music_html = """
<div style="
    background:rgba(255,255,255,0.10);
    padding:15px;
    border-radius:15px;
    text-align:center;
    color:white;
">
    <button id="musicBtn" style="
        background:#b52242;
        color:white;
        border:0;
        padding:12px 25px;
        border-radius:12px;
        font-size:16px;
        cursor:pointer;
    ">▶ 음악 재생</button>
    <p style="font-size:12px;color:white;">
        🎄 크리스마스 오리지널 멜로디
    </p>
</div>

<script>
let audioContext;
let playing = false;
let timer;
let noteIndex = 0;

const volume = VOLUME / 100;

const notes = [
    523.25, 659.25, 783.99, 659.25,
    587.33, 698.46, 880.00, 698.46,
    523.25, 659.25, 783.99, 1046.50,
    880.00, 783.99, 659.25, 587.33
];

function playNote() {
    if (!playing) return;

    const osc = audioContext.createOscillator();
    const gain = audioContext.createGain();

    osc.type = "sine";
    osc.frequency.value = notes[noteIndex];

    gain.gain.setValueAtTime(
        volume * 0.12,
        audioContext.currentTime
    );

    gain.gain.exponentialRampToValueAtTime(
        0.001,
        audioContext.currentTime + 0.4
    );

    osc.connect(gain);
    gain.connect(audioContext.destination);

    osc.start();
    osc.stop(audioContext.currentTime + 0.4);

    noteIndex = (noteIndex + 1) % notes.length;
}

document.getElementById("musicBtn").onclick = async function() {

    if (!audioContext) {
        audioContext = new (
            window.AudioContext || window.webkitAudioContext
        )();
    }

    if (audioContext.state === "suspended") {
        await audioContext.resume();
    }

    playing = !playing;

    if (playing) {
        playNote();
        timer = setInterval(playNote, 450);
        this.innerText = "⏸ 음악 정지";
    } else {
        clearInterval(timer);
        this.innerText = "▶ 음악 재생";
    }
};
</script>
"""

components.html(
    music_html.replace("VOLUME", str(volume)),
    height=105
)

st.divider()


# =====================================
# 7. 하트 수 저장
# =====================================

if "likes" not in st.session_state:
    st.session_state.likes = {
        menu: 0 for menu in menus
    }

if "heart_popup" not in st.session_state:
    st.session_state.heart_popup = False


# =====================================
# 8. 오늘의 베스트 메뉴
# =====================================

st.markdown(
    '<div class="best-title">👑 오늘의 베스트 메뉴 👑</div>',
    unsafe_allow_html=True
)

# 가장 높은 하트 수 찾기
best_count = max(st.session_state.likes.values())

# 가장 많은 하트를 받은 메뉴 찾기
best_menus = [
    menu for menu, count in st.session_state.likes.items()
    if count == best_count
]

if best_count == 0:

    st.info(
        "💗 아직 베스트 메뉴가 없어요! "
        "첫 번째 하트를 눌러 주세요!"
    )

else:

    # 공동 1등도 모두 표시
    for best_menu in best_menus:

        # 음식 사진을 크게 중앙에 표시
        col1, col2, col3 = st.columns([1, 3, 1])

        with col2:
            st.image(
                menus[best_menu],
                width=280
            )

            # 사진 아래에 메뉴 이름을 작게 표시
            st.markdown(
                f"""
                <div class="best-image-caption">
                    👑 {best_menu}
                    <br>
                    ❤️ {best_count}표
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown(
        """
        <p style="
            text-align:center;
            color:#ffe6a7;
            font-weight:bold;
            font-size:16px;
        ">
            🏆 오늘 학생들이 가장 좋아하는 메뉴!
        </p>
        """,
        unsafe_allow_html=True
    )


st.divider()


# =====================================
# 9. 하트 팝업 애니메이션
# =====================================

if st.session_state.heart_popup:

    st.markdown(
        '<div class="heart-popup">💗</div>',
        unsafe_allow_html=True
    )

    st.session_state.heart_popup = False


# =====================================
# 10. 급식 메뉴 표시
# =====================================

st.markdown("## 🍽️ 오늘의 점심 메뉴")

st.write("마음에 드는 메뉴에 하트를 눌러 주세요!")

for i, (menu, image_url) in enumerate(menus.items()):

    col1, col2, col3 = st.columns([1.2, 3, 1.3])

    with col1:
        st.image(image_url, width=85)

    with col2:
        st.markdown(
            f"""
            <div class="menu-name">
                {menu}
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:

        if st.button(
            f"❤️ {st.session_state.likes[menu]}",
            key=f"like_{i}",
            use_container_width=True
        ):

            # 해당 메뉴의 하트 수 1 증가
            st.session_state.likes[menu] += 1

            # 하트 팝업 효과 실행
            st.session_state.heart_popup = True

            # 화면 새로고침
            st.rerun()

    st.divider()


# =====================================
# 11. 전체 하트 수
# =====================================

total_likes = sum(st.session_state.likes.values())

st.markdown(
    f"""
    <div style="
        text-align:center;
        background:rgba(255,255,255,0.12);
        border-radius:18px;
        padding:20px;
    ">
        <h2>💖 총 하트 수</h2>
        <h1 style="color:#ffb6c1;">{total_likes}</h1>
        <p>여러분의 선택으로 만드는 오늘의 급식!</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")

st.markdown(
    "<p style='text-align:center;'>"
    "🎅 Merry Christmas! 🎄"
    "</p>",
    unsafe_allow_html=True
)
