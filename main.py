import streamlit as st
import streamlit.components.v1 as components
import random
import json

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
# 4. 크리스마스 디자인 (배경 + 버튼 색상)
# ==========================================

st.markdown("""
<style>

/* ---------- 멋진 오로라 밤하늘 배경 ---------- */
.stApp {
    background:
        radial-gradient(ellipse at 20% 10%, rgba(80,255,200,0.25) 0%, transparent 50%),
        radial-gradient(ellipse at 80% 20%, rgba(180,100,255,0.25) 0%, transparent 50%),
        radial-gradient(ellipse at 50% 90%, rgba(255,80,120,0.18) 0%, transparent 55%),
        linear-gradient(180deg, #050d24 0%, #0b2540 40%, #123f3a 75%, #0d2b25 100%);
    background-attachment: fixed;
    color: white;
}

/* 반짝이는 별 */
.stApp::before {
    content: "";
    position: fixed;
    top: 0; left: 0;
    width: 100%; height: 100%;
    pointer-events: none;
    z-index: 0;
    background-image:
        radial-gradient(2px 2px at 10% 15%, white, transparent),
        radial-gradient(2px 2px at 25% 40%, #ffe6a7, transparent),
        radial-gradient(1.5px 1.5px at 40% 10%, white, transparent),
        radial-gradient(2px 2px at 55% 30%, white, transparent),
        radial-gradient(2.5px 2.5px at 70% 12%, #fff3c4, transparent),
        radial-gradient(1.5px 1.5px at 85% 35%, white, transparent),
        radial-gradient(2px 2px at 92% 8%, white, transparent),
        radial-gradient(1.5px 1.5px at 15% 60%, white, transparent),
        radial-gradient(2px 2px at 60% 55%, #cfeaff, transparent),
        radial-gradient(1.5px 1.5px at 78% 70%, white, transparent),
        radial-gradient(2px 2px at 33% 80%, white, transparent),
        radial-gradient(2px 2px at 5% 90%, #ffe6a7, transparent);
    animation: twinkle 3.5s ease-in-out infinite alternate;
}

@keyframes twinkle {
    0%   { opacity: 0.35; }
    100% { opacity: 1; }
}

/* 아래쪽 눈 쌓인 언덕 */
.stApp::after {
    content: "";
    position: fixed;
    left: 0; bottom: 0;
    width: 100%;
    height: 90px;
    pointer-events: none;
    z-index: 0;
    background:
        radial-gradient(ellipse 60% 100% at 20% 100%, #ffffff 0%, #e8f4ff 60%, transparent 61%),
        radial-gradient(ellipse 70% 100% at 75% 100%, #f4faff 0%, #dcecfa 60%, transparent 61%);
    opacity: 0.9;
}

/* 본문 영역을 반투명 유리 느낌으로 */
.block-container {
    position: relative;
    z-index: 1;
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(3px);
    border-radius: 24px;
    border: 1px solid rgba(255,255,255,0.12);
    box-shadow: 0 0 40px rgba(0,0,0,0.35);
    margin-top: 15px;
    padding-bottom: 110px;
}

h1, h2, h3, p, label {
    color: white !important;
}

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 900;
    color: #ffe6a7;
    text-shadow: 0 0 15px #ffcc66, 0 0 30px #ff9a3c;
    animation: glow 2.5s ease-in-out infinite alternate;
}

@keyframes glow {
    0%   { text-shadow: 0 0 10px #ffcc66, 0 0 20px #ff9a3c; }
    100% { text-shadow: 0 0 20px #ffe6a7, 0 0 40px #ffb347; }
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
    font-size: 17px;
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
    0%   { opacity: 0; transform: translate(-50%, -50%) scale(0.1); }
    30%  { opacity: 1; transform: translate(-50%, -50%) scale(1.5); }
    100% { opacity: 0; transform: translate(-50%, -50%) scale(2.2); }
}

.snowflake {
    position: fixed;
    top: -60px;
    z-index: 99999;
    pointer-events: none;
    color: white;
    text-shadow: 0 0 5px #bdeaff, 0 0 12px white, 0 0 20px #9bdcff;
    animation: snowfall linear infinite;
    user-select: none;
}

@keyframes snowfall {
    0%   { transform: translate3d(0, -5vh, 0) rotate(0deg); opacity: 0; }
    10%  { opacity: 0.95; }
    100% { transform: translate3d(var(--drift), 110vh, 0) rotate(360deg); opacity: 0; }
}

/* ---------- 기본 버튼 ---------- */
.stButton > button {
    border-radius: 14px;
    font-weight: 900;
    font-size: 18px;
    transition: 0.2s;
    border: 2px solid white;
    color: white !important;
}

.stButton > button:hover {
    transform: scale(1.07);
}

/* ---------- 좋아요 버튼 (3번째 열 = 빨강) ---------- */
div[data-testid="stHorizontalBlock"]
> div[data-testid="stColumn"]:nth-child(3) .stButton > button {
    background: linear-gradient(135deg, #ff2e63, #d6003f);
    box-shadow: 0 0 14px rgba(255,46,99,0.8);
}

/* ---------- 싫어요 버튼 (4번째 열 = 파랑) ---------- */
div[data-testid="stHorizontalBlock"]
> div[data-testid="stColumn"]:nth-child(4) .stButton > button {
    background: linear-gradient(135deg, #2f80ff, #0b45c9);
    box-shadow: 0 0 14px rgba(47,128,255,0.8);
}

/* 구버전 streamlit 대비 */
div[data-testid="stHorizontalBlock"]
> div[data-testid="column"]:nth-child(3) .stButton > button {
    background: linear-gradient(135deg, #ff2e63, #d6003f);
    box-shadow: 0 0 14px rgba(255,46,99,0.8);
}

div[data-testid="stHorizontalBlock"]
> div[data-testid="column"]:nth-child(4) .stButton > button {
    background: linear-gradient(135deg, #2f80ff, #0b45c9);
    box-shadow: 0 0 14px rgba(47,128,255,0.8);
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
    symbols = ["❄", "❅", "❆", "✧"]

    for i in range(40):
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
# 7. 미니게임 (업그레이드 버전)
# ==========================================

empty_col, game_col = st.columns([1, 3])

with game_col:

    with st.expander("🎮 급식 피하기 (업그레이드!)", expanded=False):

        # 오늘의 급식 사진 주소와 이름을 게임에 전달
        food_images_json = json.dumps(list(menus.values()))

        game_html = """
        <div style="
            background:linear-gradient(#183d35,#10251f);
            border-radius:15px;
            padding:10px;
            color:white;
            text-align:center;
            font-family:sans-serif;
        ">

            <h3 style="color:#ffe6a7;margin:4px;">🍱 급식 피하기!</h3>

            <p style="font-size:12px;color:white;margin:4px;">
                오늘의 급식을 피하세요! ⭐은 보너스!
            </p>

            <canvas id="game"
                width="360"
                height="420"
                style="
                    width:100%;
                    max-width:360px;
                    border-radius:12px;
                    touch-action:none;
                    border:3px solid #ffe6a7;
                ">
            </canvas>

            <p id="info" style="color:white;font-weight:bold;margin:6px;">
                점수: 0 | 레벨: 1 | ❤️❤️❤️ | 최고: 0
            </p>

            <button id="start"
                style="
                    background:#b52242;
                    color:white;
                    border:0;
                    border-radius:10px;
                    padding:10px 20px;
                    cursor:pointer;
                    font-weight:bold;
                ">
                게임 시작
            </button>

            <button id="pause"
                style="
                    background:#2f80ff;
                    color:white;
                    border:0;
                    border-radius:10px;
                    padding:10px 20px;
                    cursor:pointer;
                    font-weight:bold;
                    margin-left:6px;
                ">
                일시정지
            </button>

            <p style="font-size:11px;color:white;">
                ← → (또는 A, D) 방향키 / 화면 터치·드래그로 이동
            </p>

        </div>

        <script>

        const canvas = document.getElementById("game");
        const ctx = canvas.getContext("2d");
        const info = document.getElementById("info");

        const W = canvas.width;
        const H = canvas.height;

        // ----- 오늘의 급식 사진 불러오기 -----
        const imageUrls = FOOD_IMAGES;
        const foodImages = [];
        let loadedCount = 0;

        imageUrls.forEach(url => {
            const img = new Image();
            img.crossOrigin = "anonymous";
            img.onload = () => { loadedCount++; };
            img.src = url;
            foodImages.push(img);
        });

        // ----- 게임 상태 -----
        let player = { x: W / 2 - 22, y: H - 60, w: 44, h: 44 };
        let foods = [];
        let stars = [];
        let particles = [];
        let bgStars = [];
        let score = 0;
        let level = 1;
        let lives = 3;
        let best = Number(localStorage.getItem("meal_best") || 0);
        let running = false;
        let paused = false;
        let invincible = 0;
        let frame = 0;
        let animation;
        let keys = {};

        for (let i = 0; i < 40; i++) {
            bgStars.push({
                x: Math.random() * W,
                y: Math.random() * H,
                r: Math.random() * 1.6 + 0.4,
                s: Math.random() * 0.5 + 0.2
            });
        }

        function updateInfo() {
            let hearts = "";
            for (let i = 0; i < lives; i++) hearts += "❤️";
            if (lives <= 0) hearts = "💔";
            info.innerText =
                "점수: " + score +
                " | 레벨: " + level +
                " | " + hearts +
                " | 최고: " + best;
        }

        function drawBackground() {
            const g = ctx.createLinearGradient(0, 0, 0, H);
            g.addColorStop(0, "#0b1f4a");
            g.addColorStop(0.6, "#1d5a7a");
            g.addColorStop(1, "#3fa58a");
            ctx.fillStyle = g;
            ctx.fillRect(0, 0, W, H);

            ctx.fillStyle = "white";
            bgStars.forEach(s => {
                s.y += s.s;
                if (s.y > H) { s.y = 0; s.x = Math.random() * W; }
                ctx.beginPath();
                ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
                ctx.fill();
            });

            // 바닥 눈
            ctx.fillStyle = "#f4faff";
            ctx.fillRect(0, H - 14, W, 14);
        }

        function drawPlayer() {
            // 깜빡이는 무적 효과
            if (invincible > 0 && Math.floor(invincible / 5) % 2 === 0) return;

            ctx.font = "40px Arial";
            ctx.textAlign = "left";
            ctx.fillText("🏃", player.x, player.y + 36);
        }

        function createFood() {
            const size = 44 + Math.random() * 14;
            foods.push({
                x: Math.random() * (W - size),
                y: -size,
                size: size,
                speed: 2 + Math.random() * 2 + level * 0.5,
                img: foodImages[Math.floor(Math.random() * foodImages.length)],
                angle: 0,
                spin: (Math.random() - 0.5) * 0.08
            });
        }

        function createStar() {
            stars.push({
                x: Math.random() * (W - 30),
                y: -30,
                speed: 2.5 + level * 0.3
            });
        }

        function burst(x, y, color) {
            for (let i = 0; i < 14; i++) {
                particles.push({
                    x: x, y: y,
                    vx: (Math.random() - 0.5) * 6,
                    vy: (Math.random() - 0.5) * 6,
                    life: 30,
                    color: color
                });
            }
        }

        function drawFood(f) {
            ctx.save();
            ctx.translate(f.x + f.size / 2, f.y + f.size / 2);
            ctx.rotate(f.angle);

            if (f.img && f.img.complete && f.img.naturalWidth > 0) {
                // 둥근 사진으로 그리기
                ctx.beginPath();
                ctx.arc(0, 0, f.size / 2, 0, Math.PI * 2);
                ctx.closePath();
                ctx.save();
                ctx.clip();
                ctx.drawImage(f.img, -f.size / 2, -f.size / 2, f.size, f.size);
                ctx.restore();

                ctx.lineWidth = 3;
                ctx.strokeStyle = "white";
                ctx.beginPath();
                ctx.arc(0, 0, f.size / 2, 0, Math.PI * 2);
                ctx.stroke();
            } else {
                // 사진이 아직 로딩 중일 때 임시 원
                ctx.fillStyle = "#ffe6a7";
                ctx.beginPath();
                ctx.arc(0, 0, f.size / 2, 0, Math.PI * 2);
                ctx.fill();
            }

            ctx.restore();
        }

        function hitFood(f) {
            // 사진이 원이므로 조금 여유있게 충돌 판정
            const fx = f.x + f.size / 2;
            const fy = f.y + f.size / 2;
            const px = player.x + player.w / 2;
            const py = player.y + player.h / 2;
            const dist = Math.hypot(fx - px, fy - py);
            return dist < f.size / 2 + player.w / 2 - 12;
        }

        function endGame() {
            running = false;
            cancelAnimationFrame(animation);

            if (score > best) {
                best = score;
                localStorage.setItem("meal_best", best);
            }
            updateInfo();

            ctx.fillStyle = "rgba(0,0,0,0.7)";
            ctx.fillRect(0, 0, W, H);

            ctx.fillStyle = "white";
            ctx.textAlign = "center";
            ctx.font = "bold 30px Arial";
            ctx.fillText("게임 종료!", W / 2, H / 2 - 20);

            ctx.font = "20px Arial";
            ctx.fillText("점수: " + score + "  (레벨 " + level + ")", W / 2, H / 2 + 15);
            ctx.fillText("최고 점수: " + best, W / 2, H / 2 + 45);

            ctx.font = "15px Arial";
            ctx.fillStyle = "#ffe6a7";
            ctx.fillText("'게임 시작'을 눌러 다시 도전!", W / 2, H / 2 + 80);
            ctx.textAlign = "left";
        }

        function gameLoop() {

            if (!running) return;

            if (paused) {
                animation = requestAnimationFrame(gameLoop);
                return;
            }

            frame++;
            drawBackground();

            // 이동
            if (keys["ArrowLeft"] || keys["a"]) player.x -= 6;
            if (keys["ArrowRight"] || keys["d"]) player.x += 6;
            player.x = Math.max(0, Math.min(W - player.w, player.x));

            // 레벨 업 (점수 10점마다)
            const newLevel = Math.floor(score / 10) + 1;
            if (newLevel > level) {
                level = newLevel;
                burst(W / 2, H / 2, "#ffe6a7");
            }

            // 급식 생성 (레벨이 높을수록 더 자주)
            if (Math.random() < 0.025 + level * 0.008) createFood();

            // 별 아이템 생성
            if (Math.random() < 0.004) createStar();

            if (invincible > 0) invincible--;

            // 급식 이동 / 그리기 / 충돌
            for (let f of foods) {
                f.y += f.speed;
                f.angle += f.spin;
                drawFood(f);

                if (invincible === 0 && hitFood(f)) {
                    lives--;
                    invincible = 90;
                    f.y = H + 100;
                    burst(player.x + 22, player.y + 22, "#ff5c5c");

                    if (lives <= 0) {
                        updateInfo();
                        endGame();
                        return;
                    }
                    updateInfo();
                }
            }

            // 별 아이템
            for (let s of stars) {
                s.y += s.speed;
                ctx.font = "30px Arial";
                ctx.textAlign = "left";
                ctx.fillText("⭐", s.x, s.y + 28);

                const dist = Math.hypot(
                    s.x + 15 - (player.x + player.w / 2),
                    s.y + 15 - (player.y + player.h / 2)
                );
                if (dist < 32) {
                    score += 5;
                    s.y = H + 100;
                    burst(s.x + 15, s.y, "#ffe14d");
                    updateInfo();
                }
            }

            // 파티클
            particles.forEach(p => {
                p.x += p.vx;
                p.y += p.vy;
                p.life--;
                ctx.globalAlpha = Math.max(0, p.life / 30);
                ctx.fillStyle = p.color;
                ctx.fillRect(p.x, p.y, 4, 4);
            });
            ctx.globalAlpha = 1;
            particles = particles.filter(p => p.life > 0);

            // 화면 밖으로 나간 급식 = 피함 → 점수
            foods = foods.filter(f => {
                if (f.y > H + 20) {
                    if (f.y < H + 90) {
                        score++;
                        updateInfo();
                    }
                    return false;
                }
                return true;
            });
            stars = stars.filter(s => s.y < H + 40);

            drawPlayer();

            animation = requestAnimationFrame(gameLoop);
        }

        document.addEventListener("keydown", e => {
            keys[e.key] = true;
            if (["ArrowLeft", "ArrowRight"].includes(e.key)) e.preventDefault();
        });

        document.addEventListener("keyup", e => {
            keys[e.key] = false;
        });

        function moveByPointer(e) {
            if (!running || paused) return;
            const rect = canvas.getBoundingClientRect();
            player.x = (
                (e.clientX - rect.left) * W / rect.width
            ) - player.w / 2;
            player.x = Math.max(0, Math.min(W - player.w, player.x));
        }

        canvas.addEventListener("pointermove", moveByPointer);
        canvas.addEventListener("pointerdown", moveByPointer);

        document.getElementById("start").onclick = () => {
            cancelAnimationFrame(animation);

            player.x = W / 2 - player.w / 2;
            foods = [];
            stars = [];
            particles = [];
            score = 0;
            level = 1;
            lives = 3;
            invincible = 0;
            paused = false;
            running = true;
            document.getElementById("pause").innerText = "일시정지";

            updateInfo();
            gameLoop();
        };

        document.getElementById("pause").onclick = function() {
            if (!running) return;
            paused = !paused;
            this.innerText = paused ? "계속하기" : "일시정지";
        };

        // 시작 화면
        drawBackground();
        ctx.textAlign = "center";
        ctx.font = "60px Arial";
        ctx.fillText("🏃", W / 2, H / 2);
        ctx.font = "bold 22px Arial";
        ctx.fillStyle = "#ffe6a7";
        ctx.fillText("준비됐나요?", W / 2, H / 2 + 50);
        ctx.textAlign = "left";
        updateInfo();

        </script>
        """

        game_html = game_html.replace("FOOD_IMAGES", food_images_json)

        components.html(game_html, height=640, scrolling=False)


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

scores = {
    menu: data["likes"] - data["dislikes"]
    for menu, data in st.session_state.votes.items()
}

best_score = max(scores.values())

best_menus = [
    menu for menu, score in scores.items()
    if score == best_score
]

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
