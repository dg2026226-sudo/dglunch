
import streamlit as st
import streamlit.components.v1 as components
import time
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
# 2. 크리스마스 디자인 CSS
# =====================================

st.markdown("""
<style>

/* 전체 배경 */
.stApp {
    background: linear-gradient(
        160deg,
        #102d27,
        #174b3d,
        #102d27
    );
    color: white;
}

/* 기본 글자 */
h1, h2, h3, p, label {
    color: white !important;
}

/* 제목 */
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 900;
    color: #ffe6a7;
    text-shadow: 0 0 15px #ffcc66;
    margin-bottom: 10px;
}

/* 설명 */
.sub-title {
    text-align: center;
    color: #ffffff;
    font-size: 16px;
}

/* 메뉴 카드 */
.menu-card {
    background: rgba(255,255,255,0.10);
    border: 1px solid rgba(255,255,255,0.2);
    border-radius: 18px;
    padding: 12px;
    margin-bottom: 10px;
}

/* 베스트 메뉴 */
.best-card {
    background: linear-gradient(
        135deg,
        #fff0b3,
        #e9a83d
    );
    color: #702b16;
    border-radius: 22px;
    padding: 22px;
    text-align: center;
    box-shadow: 0 0 25px rgba(255,210,100,0.5);
    margin-bottom: 25px;
}

.best-card h2,
.best-card p {
    color: #702b16 !important;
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

/* 눈송이 */
.snowflake {
    position: fixed;
    top: -20px;
    color: white;
    font-size: 18px;
    pointer-events: none;
    z-index: 99999;
    animation: snowfall linear infinite;
}

@keyframes snowfall {
    0% {
        transform: translateY(-10px) rotate(0deg);
        opacity: 0;
    }
    10% {
        opacity: 0.9;
    }
    100% {
        transform: translateY(110vh) rotate(360deg);
        opacity: 0;
    }
}

/* 버튼 */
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

/* 구분선 */
hr {
    border-color: rgba(255,255,255,0.2);
}

</style>
""", unsafe_allow_html=True)


# =====================================
# 3. 눈송이 파티클 효과
# =====================================

snow_html = """
<div id="snow-container"></div>

<style>
.snow {
    position: fixed;
    top: -20px;
    color: white;
    pointer-events: none;
    z-index: 99998;
    animation: fall linear infinite;
}

@keyframes fall {
    0% {
        transform: translateY(0);
        opacity: 0;
    }
    15% {
        opacity: 0.8;
    }
    100% {
        transform: translateY(110vh);
        opacity: 0;
    }
}
</style>

<script>
const container = document.getElementById("snow-container");

for (let i = 0; i < 35; i++) {
    const snow = document.createElement("div");
    snow.className = "snow";
    snow.innerHTML = ["❄", "❅", "✧", "·"][Math.floor(Math.random()*4)];

    snow.style.left = Math.random() * 100 + "%";
    snow.style.fontSize = (Math.random() * 15 + 8) + "px";
    snow.style.animationDuration = (Math.random() * 8 + 5) + "s";
    snow.style.animationDelay = (Math.random() * 8) + "s";

    container.appendChild(snow);
}
</script>
"""

components.html(snow_html, height=0)


# =====================================
# 4. 앱 제목
# =====================================

st.markdown(
    '<div class="main-title">🎄 두근두근 급식실 💗</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">12월 3일 (목) 점심 메뉴</div>',
    unsafe_allow_html=True
)

st.write("")


# =====================================
# 5. 크리스마스 배경음악
# =====================================

st.markdown("### 🎵 크리스마스 음악")

volume = st.slider(
    "🔊 배경음악 음량",
    min_value=0,
    max_value=100,
    value=15
)

# 저작권이 있는 기존 노래 대신 직접 만든 멜로디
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

// 크리스마스 분위기의 오리지널 멜로디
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
        audioContext = new (window.AudioContext || window.webkitAudioContext)();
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
# 6. 메뉴와 사진 주소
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

best_count = max(st.session_state.likes.values())

best_menus = [
    menu for menu, count in st.session_state.likes.items()
    if count == best_count
]

st.markdown("## 👑 오늘의 베스트 메뉴")

if best_count == 0:
    st.info("아직 베스트 메뉴가 없어요! 첫 번째 하트를 눌러 보세요 💗")

else:
    # 가장 많은 하트를 받은 메뉴 표시
    if len(best_menus) == 1:
        best_menu = best_menus[0]

        st.markdown(f"""
        <div class="best-card">
            <div style="font-size:55px;">👑</div>
            <h2>🏆 오늘의 베스트 메뉴</h2>
            <h2>{best_menu}</h2>
            <p style="font-size:22px;">❤️ {best_count}표</p>
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown(f"""
        <div class="best-card">
            <div style="font-size:45px;">👑</div>
            <h2>🏆 공동 베스트 메뉴</h2>
            <h2>{" · ".join(best_menus)}</h2>
            <p>❤️ {best_count}표</p>
        </div>
        """, unsafe_allow_html=True)


# =====================================
# 9. 하트 팝업 효과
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
            f"<div style='padding-top:22px; font-size:17px;'>"
            f"<b>{menu}</b></div>",
            unsafe_allow_html=True
        )

    with col3:
        if st.button(
            f"❤️ {st.session_state.likes[menu]}",
            key=f"like_{i}",
            use_container_width=True
        ):
            st.session_state.likes[menu] += 1
            st.session_state.heart_popup = True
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
    "<p style='text-align:center;'>🎅 Merry Christmas! 🎄</p>",
    unsafe_allow_html=True
)
