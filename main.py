
import streamlit as st
import streamlit.components.v1 as components
import random

# ==========================================
# 1. 페이지 설정
# ==========================================

st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🎄",
    layout="centered"
)


# ==========================================
# 2. 메뉴와 사진 주소
# ==========================================

menus = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
}


# ==========================================
# 3. 투표 데이터 저장
# ==========================================

if "votes" not in st.session_state:
    st.session_state.votes = {
        menu: {"likes": 0, "dislikes": 0}
        for menu in menus
    }

if "heart_popup" not in st.session_state:
    st.session_state.heart_popup = False


# ==========================================
# 4. 크리스마스 디자인
# ==========================================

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

.main-title {
    text-align: center;
    font-size: 40px;
    font-weight: 900;
    color: #ffe6a7;
    text-shadow: 0 0 15px #ffcc66;
}

.best-title {
    text-align: center;
    color: #ffe6a7;
    font-size: 27px;
    font-weight: 900;
    margin: 20px 0;
}

.best-caption {
    text-align: center;
    color: #ffe6a7;
    font-size: 15px;
    font-weight: bold;
    margin-top: 8px;
}

.menu-name {
    font-size: 16px;
    font-weight: bold;
    padding-top: 20px;
}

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
    100% {
        opacity: 0;
        transform: translate(-50%, -50%) scale(2.2);
    }
}

.snowflake {
    position: fixed;
    top: -60px;
    z-index: 99999;
    pointer-events: none;
    color: white;
    text-shadow:
        0 0 5px #bdeaff,
        0 0 12px white,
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
    100% {
        transform: translate3d(var(--drift), 110vh, 0)
                   rotate(360deg);
        opacity: 0;
    }
}

.stButton > button {
    border-radius: 13px;
    font-weight: bold;
    transition: 0.2s;
}

.stButton > button:hover {
    transform: scale(1.04);
}

hr {
    border-color: rgba(255,255,255,0.2);
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 5. 눈 결정 파티클
# ==========================================

top_left, top_right = st.columns([5, 1])

with top_right:
    snow_off = st.checkbox("❄ 눈 끄기", value=False)

if not snow_off:

    snow_html = ""

    for i in range(40):

        symbols = ["❄", "❅", "❆", "✧"]

        snow_html += f"""
        <span class="snowflake"
            style="
                left:{random.randint(0, 100)}%;
                font-size:{random.randint(15, 35)}px;
                animation-duration:{random.randint(7, 18)}s;
                animation-delay:{random.randint(-18, 0)}s;
                --drift:{random.randint(-100, 100)}px;
            ">
            {random.choice(symbols)}
        </span>
        """

    st.markdown(snow_html, unsafe_allow_html=True)


# ==========================================
# 6. 앱 제목
# ==========================================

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


# ==========================================
# 7. 오른쪽 위 미니게임
# ==========================================

empty_col, game_col = st.columns([3, 2])

with game_col:

    with st.expander("🎮 급식 피하기", expanded=False):

        game_html = """
        <div style="
            background:linear-gradient(#183d35,#10251f);
            border-radius:15px;
            padding:8px;
            color:white;
            text-align:center;
            font-family:sans-serif;
        ">

            <h3 style="color:#ffe6a7;">🍱 급식 피하기!</h3>

            <p style="font-size:12px;color:white;">
                떨어지는 음식을 피하세요!
            </p>

            <canvas id="game"
                width="300"
                height="330"
                style="
                    width:100%;
                    max-width:300px;
                    background:#e3f5ff;
                    border-radius:12px;
                    touch-action:none;
                ">
            </canvas>

            <p id="score" style="color:white;">
                점수: 0
            </p>

            <button id="start"
                style="
                    background:#b52242;
                    color:white;
                    border:0;
                    border-radius:10px;
                    padding:10px 20px;
                    cursor:pointer;
                ">
                게임 시작
            </button>

            <p style="font-size:11px;color:white;">
                ← → 방향키 또는 화면 터치로 이동
            </p>

        </div>

        <script>

        const canvas = document.getElementById("game");
        const ctx = canvas.getContext("2d");
        const scoreText = document.getElementById("score");

        let player = {
            x: 135,
            y: 280
        };

        let foods = [];
        let score = 0;
        let running = false;
        let animation;
        let keys = {};

        const foodTypes = ["🍚","🍗","🍞","🥣","🥬","🍡"];

        function drawPlayer() {
            ctx.font = "32px Arial";
            ctx.fillText("🏃", player.x, player.y + 28);
        }

        function createFood() {
            foods.push({
                x: Math.random() * 260,
                y: -30,
                speed: 2 + Math.random() * 3,
                emoji: foodTypes[
                    Math.floor(Math.random() * foodTypes.length)
                ]
            });
        }

        function gameLoop() {

            if (!running) return;

            ctx.clearRect(0, 0, 300, 330);

            ctx.fillStyle = "#e3f5ff";
            ctx.fillRect(0, 0, 300, 330);

            if (keys["ArrowLeft"] || keys["a"]) {
                player.x -= 5;
            }

            if (keys["ArrowRight"] || keys["d"]) {
                player.x += 5;
            }

            player.x = Math.max(0, Math.min(260, player.x));

            if (Math.random() < 0.035) {
                createFood();
            }

            foods.forEach(food => {
                food.y += food.speed;

                ctx.font = "27px Arial";
                ctx.fillText(food.emoji, food.x, food.y);
            });

            for (let food of foods) {

                if (
                    food.x < player.x + 35 &&
                    food.x + 25 > player.x &&
                    food.y > player.y - 25 &&
                    food.y < player.y + 35
                ) {

                    running = false;
                    cancelAnimationFrame(animation);

                    ctx.fillStyle = "rgba(0,0,0,0.65)";
                    ctx.fillRect(0,0,300,330);

                    ctx.fillStyle = "white";
                    ctx.textAlign = "center";
                    ctx.font = "bold 25px Arial";
                    ctx.fillText("게임 종료!",150,150);

                    ctx.font = "18px Arial";
                    ctx.fillText("점수: " + score,150,185);

                    ctx.textAlign = "left";
                    return;
                }
            }

            foods = foods.filter(food => {

                if (food.y > 340) {
                    score++;
                    scoreText.innerText = "점수: " + score;
                    return false;
                }

                return true;
            });

            drawPlayer();

            animation = requestAnimationFrame(gameLoop);
        }

        document.addEventListener("keydown", e => {
            keys[e.key] = true;
        });

        document.addEventListener("keyup", e => {
            keys[e.key] = false;
        });

        canvas.addEventListener("pointermove", e => {

            if (!running) return;

            const rect = canvas.getBoundingClientRect();

            player.x = (
                (e.clientX - rect.left) *
                canvas.width / rect.width
            ) - 17;

            player.x = Math.max(0, Math.min(260, player.x));
        });

        document.getElementById("start").onclick = () => {

            cancelAnimationFrame(animation);

            player.x = 135;
            foods = [];
            score = 0;
            running = true;

            scoreText.innerText = "점수: 0";

            gameLoop();
        };

        ctx.fillStyle = "#e3f5ff";
        ctx.fillRect(0,0,300,330);

        ctx.font = "50px Arial";
        ctx.fillText("🏃",125,190);

        ctx.font = "20px Arial";
        ctx.fillStyle = "#174b3d";
        ctx.fillText("준비됐나요?",85,240);

        </script>
        """

        components.html(game_html, height=480, scrolling=False)


# ==========================================
# 8. 크리스마스 배경음악
# ==========================================

st.markdown("### 🎵 크리스마스 음악")

volume = st.slider(
    "🔊 배경음악 음량",
    0, 100, 15
)

music_html = """
<div style="
    background:rgba(255,255,255,0.10);
    padding:15px;
    border-radius:15px;
    text-align:center;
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
    523.25,659.25,783.99,659.25,
    587.33,698.46,880.00,698.46,
    523.25,659.25,783.99,1046.50,
    880.00,783.99,659.25,587.33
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
        timer = setInterval(playNote,450);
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


# ==========================================
# 9. 오늘의 베스트 메뉴
# ==========================================

st.markdown(
    '<div class="best-title">👑 오늘의 베스트 메뉴 👑</div>',
    unsafe_allow_html=True
)

# 좋아요에서 싫어요를 뺀 점수 계산
scores = {
    menu: data["likes"] - data["dislikes"]
    for menu, data in st.session_state.votes.items()
}

best_score = max(scores.values())

best_menus = [
    menu for menu, score in scores.items()
    if score == best_score
]

# 아무도 투표하지 않았을 때
total_votes = sum(
    data["likes"] + data["dislikes"]
    for data in st.session_state.votes.values()
)

if total_votes == 0:

    st.info(
        "💗 아직 투표가 없어요! "
        "첫 번째 투표를 해주세요!"
    )

else:

    # 공동 1등 메뉴도 모두 표시
    for best_menu in best_menus:

        col1, col2, col3 = st.columns([1.1, 3, 0.9])

        with col2:

            st.image(
                menus[best_menu],
                width=280
            )

            st.markdown(
                f"""
                <div class="best-caption">
                    👑 {best_menu}
                    <br>
                    ❤️ 좋아요 {st.session_state.votes[best_menu]['likes']}
                    &nbsp;
                    👎 싫어요 {st.session_state.votes[best_menu]['dislikes']}
                    <br>
                    ⭐ 점수 {scores[best_menu]}
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown(
        """
        <p style="text-align:center;color:#ffe6a7;">
        🏆 학생들이 선택한 오늘의 인기 메뉴!
        </p>
        """,
        unsafe_allow_html=True
    )

st.divider()


# ==========================================
# 10. 하트 팝업 애니메이션
# ==========================================

if st.session_state.heart_popup:

    st.markdown(
        '<div class="heart-popup">💗</div>',
        unsafe_allow_html=True
    )

    st.session_state.heart_popup = False


# ==========================================
# 11. 급식 메뉴와 좋아요 / 싫어요
# ==========================================

st.markdown("## 🍽️ 오늘의 점심 메뉴")

st.write(
    "좋아하는 메뉴에는 ❤️, "
    "싫어하는 메뉴에는 👎를 눌러 주세요!"
)

for i, (menu, image_url) in enumerate(menus.items()):

    col1, col2, col3, col4 = st.columns(
        [1.2, 2.7, 1.1, 1.1]
    )

    with col1:
        st.image(image_url, width=80)

    with col2:
        st.markdown(
            f'<div class="menu-name">{menu}</div>',
            unsafe_allow_html=True
        )

    with col3:

        if st.button(
            f"❤️ {st.session_state.votes[menu]['likes']}",
            key=f"like_{i}",
            use_container_width=True
        ):

            st.session_state.votes[menu]["likes"] += 1
            st.session_state.heart_popup = True

            st.rerun()

    with col4:

        if st.button(
            f"👎 {st.session_state.votes[menu]['dislikes']}",
            key=f"dislike_{i}",
            use_container_width=True
        ):

            st.session_state.votes[menu]["dislikes"] += 1

            st.rerun()

    st.divider()


# ==========================================
# 12. 전체 투표 결과
# ==========================================

total_likes = sum(
    data["likes"]
    for data in st.session_state.votes.values()
)

total_dislikes = sum(
    data["dislikes"]
    for data in st.session_state.votes.values()
)

st.markdown(
    f"""
    <div style="
        text-align:center;
        background:rgba(255,255,255,0.12);
        border-radius:18px;
        padding:20px;
    ">
        <h2>💖 전체 투표 결과</h2>
        <h2 style="color:#ffb6c1;">
            ❤️ {total_likes}
        </h2>
        <h2>
            👎 {total_dislikes}
        </h2>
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
