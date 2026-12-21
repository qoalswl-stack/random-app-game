import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="지오-디노 대시 HELL 에디션", page_icon="🔥", layout="centered")

st.title("🔥 지오-디노 대시: 하드코어 에디션")

selected_stage = st.sidebar.selectbox(
    "시작 단계 선택",
    ["EASY (매운맛)", "NORMAL (불닭맛)", "HARD (지옥맛)"],
    index=0
)
stage_index = {
    "EASY (매운맛)": 0,
    "NORMAL (불닭맛)": 1,
    "HARD (지옥맛)": 2
}[selected_stage]

game_html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    display: flex;
    flex-direction: column;
    align-items: center;
    background: transparent;
    font-family: 'Malgun Gothic', sans-serif;
    user-select: none;
    touch-action: manipulation;
  }}
  .game-wrapper {{
    position: relative;
    width: 100%;
    max-width: 720px;
  }}
  canvas {{
    border-radius: 14px;
    box-shadow: 0 10px 28px rgba(0,0,0,0.28);
    cursor: pointer;
    width: 100%;
    display: block;
  }}
  .hud {{
    width: 100%;
    max-width: 720px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 8px;
    font-weight: bold;
    font-size: 14px;
    color: #222;
    gap: 8px;
  }}
  .progress-wrap {{
    flex: 1;
    height: 14px;
    background: #dcdcdc;
    border-radius: 10px;
    overflow: hidden;
  }}
  .progress-bar {{
    height: 100%;
    width: 0%;
    background: linear-gradient(90deg, #ff416c, #ff4b2b);
    transition: width 0.06s linear;
  }}
  .help-btn {{
    background: #222;
    color: #fff;
    border: none;
    border-radius: 8px;
    padding: 4px 10px;
    font-size: 12px;
    font-weight: bold;
    cursor: pointer;
  }}
  .help-btn:hover {{
    background: #444;
  }}

  /* 처음에 뜨는 조작법 안내 창 (모달) */
  .modal-overlay {{
    position: absolute;
    inset: 0;
    background: rgba(10, 10, 18, 0.88);
    border-radius: 14px;
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 16px;
    z-index: 10;
  }}
  .modal-overlay.hidden {{
    display: none;
  }}
  .modal-box {{
    background: #ffffff;
    color: #1f2937;
    width: 100%;
    max-width: 520px;
    border-radius: 14px;
    padding: 18px 20px;
    box-shadow: 0 12px 30px rgba(0,0,0,0.4);
    text-align: center;
  }}
  .modal-box h2 {{
    font-size: 20px;
    margin-bottom: 12px;
    color: #111827;
  }}
  .controls-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-bottom: 12px;
    text-align: left;
  }}
  .ctrl-card {{
    background: #f3f4f6;
    border-radius: 10px;
    padding: 10px 12px;
    font-size: 12.5px;
    line-height: 1.5;
  }}
  .ctrl-card strong {{
    display: block;
    font-size: 13.5px;
    margin-bottom: 4px;
    color: #e11d48;
  }}
  .key {{
    display: inline-block;
    background: #fff;
    border: 1px solid #cbd5e1;
    border-radius: 5px;
    padding: 1px 6px;
    font-weight: bold;
    font-size: 11.5px;
    box-shadow: 0 1px 0 #cbd5e1;
  }}
  .tips {{
    background: #fff7ed;
    border: 1px solid #fed7aa;
    border-radius: 8px;
    padding: 8px 10px;
    font-size: 12px;
    color: #9a3412;
    margin-bottom: 14px;
    line-height: 1.45;
  }}
  .start-btn {{
    background: linear-gradient(90deg, #ff416c, #ff4b2b);
    color: #fff;
    border: none;
    border-radius: 10px;
    padding: 10px 26px;
    font-size: 15px;
    font-weight: bold;
    cursor: pointer;
    box-shadow: 0 4px 12px rgba(255, 65, 108, 0.35);
  }}
  .start-btn:hover {{
    filter: brightness(1.06);
  }}
</style>
</head>
<body>
  <div class="hud">
    <span id="stageLabel">STAGE: EASY</span>
    <div class="progress-wrap"><div class="progress-bar" id="progressBar"></div></div>
    <span id="pctLabel">0%</span>
    <button class="help-btn" id="openHelpBtn">❓ 조작법</button>
  </div>

  <div class="game-wrapper">
    <canvas id="game" width="720" height="320"></canvas>

    <!-- 조작법 안내 창 -->
    <div class="modal-overlay" id="guideModal">
      <div class="modal-box">
        <h2>🎮 게임 조작법 안내</h2>
        <div class="controls-grid">
          <div class="ctrl-card">
            <strong>⬆️ 점프</strong>
            💻 PC: <span class="key">Space</span> 또는 <span class="key">↑</span><br>
            📱 폰: 화면 <b>오른쪽</b> 터치
          </div>
          <div class="ctrl-card">
            <strong>⬇️ 숙이기 / 급강하</strong>
            💻 PC: <span class="key">↓</span> 또는 <span class="key">S</span> (길게)<br>
            📱 폰: 화면 <b>왼쪽</b> 길게 터치
          </div>
        </div>
        <div class="tips">
          🟨 <b>노란 비행체:</b> 숙여서 통과!<br>
          🟪 <b>보라색 블록 (HARD):</b> 위아래로 움직이니 타이밍 주의!<br>
          💡 점프 중 <b>↓ / S</b>를 누르면 빠르게 땅으로 떨어집니다.
        </div>
        <button class="start-btn" id="closeHelpBtn">확인! 게임하러 가기 🚀</button>
      </div>
    </div>
  </div>

<script>
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
const stageLabel = document.getElementById("stageLabel");
const progressBar = document.getElementById("progressBar");
const pctLabel = document.getElementById("pctLabel");
const guideModal = document.getElementById("guideModal");
const openHelpBtn = document.getElementById("openHelpBtn");
const closeHelpBtn = document.getElementById("closeHelpBtn");

const STAGES = [
  {{
    name: "EASY",
    bgTop: "#4facfe", bgBottom: "#00f2fe",
    ground: "#1B5E20", player: "#FF5252",
    obstacle: "#145A32", speed: 7.8,
    goal: 1300, minGap: 205, maxGap: 295,
    allowDouble: true, allowTriple: false, allowFly: true, allowSqueeze: false, allowMoving: false
  }},
  {{
    name: "NORMAL",
    bgTop: "#c31432", bgBottom: "#240b36",
    ground: "#111", player: "#FFD93D",
    obstacle: "#FF9F1C", speed: 10.2,
    goal: 1800, minGap: 195, maxGap: 270,
    allowDouble: true, allowTriple: true, allowFly: true, allowSqueeze: true, allowMoving: false
  }},
  {{
    name: "HARD",
    bgTop: "#09090b", bgBottom: "#1a002b",
    ground: "#ff006e", player: "#00f5d4",
    obstacle: "#ff006e", speed: 12.6,
    goal: 2300, minGap: 190, maxGap: 255,
    allowDouble: true, allowTriple: true, allowFly: true, allowSqueeze: true, allowMoving: true
  }}
];

let stageIdx = {stage_index};
let state = "READY"; // READY, PLAY, DEAD, CLEAR, ALL_CLEAR
let isGuideOpen = true; // 처음 진입 시 조작법 창 열림
let distance = 0;
let attempts = 1;
let obstacles = [];
let nextSpawn = 200;
let shake = 0;
let tick = 0;

const groundY = 252;
const player = {{
  x: 110, y: groundY - 34, size: 34,
  vy: 0, gravity: 0.98, jumpPower: -14.8,
  onGround: true, ducking: false, angle: 0
}};

function resetStage(keepAttempt = false) {{
  distance = 0;
  obstacles = [];
  nextSpawn = 190;
  player.y = groundY - player.size;
  player.vy = 0;
  player.onGround = true;
  player.ducking = false;
  player.angle = 0;
  shake = 0;
  if (!keepAttempt) attempts = 1;
  updateHUD();
}}

function updateHUD() {{
  const s = STAGES[stageIdx];
  const pct = Math.min(100, Math.floor((distance / s.goal) * 100));
  stageLabel.textContent = `STAGE: ${{s.name}} (도전 ${{attempts}}회)`;
  progressBar.style.width = pct + "%";
  pctLabel.textContent = pct + "%";
}}

function spawnObstacle() {{
  const s = STAGES[stageIdx];
  const r = Math.random();
  const baseX = canvas.width + 30;

  if (s.allowSqueeze && r < 0.22) {{
    obstacles.push({{ type: "spike", x: baseX, y: groundY - 30, w: 24, h: 30 }});
    obstacles.push({{ type: "block", x: baseX - 10, y: groundY - 135, w: 46, h: 42 }});
  }} else if (s.allowMoving && r < 0.38) {{
    obstacles.push({{
      type: "moving", x: baseX, y: groundY - 82, baseY: groundY - 82,
      w: 32, h: 32, phase: Math.random() * Math.PI * 2
    }});
  }} else if (s.allowFly && r < 0.56) {{
    obstacles.push({{ type: "fly", x: baseX, y: groundY - 58, w: 42, h: 24 }});
  }} else if (s.allowTriple && r < 0.72) {{
    for (let i = 0; i < 3; i++) {{
      obstacles.push({{ type: "spike", x: baseX + i * 24, y: groundY - 34, w: 24, h: 34 }});
    }}
  }} else if (s.allowDouble && r < 0.86) {{
    obstacles.push({{ type: "spike", x: baseX, y: groundY - 36, w: 26, h: 36 }});
    obstacles.push({{ type: "spike", x: baseX + 26, y: groundY - 36, w: 26, h: 36 }});
  }} else {{
    obstacles.push({{ type: "block", x: baseX, y: groundY - 52, w: 34, h: 52 }});
  }}

  nextSpawn = s.minGap + Math.random() * (s.maxGap - s.minGap);
}}

function playerBox() {{
  const h = player.ducking && player.onGround ? player.size * 0.55 : player.size;
  const y = player.ducking && player.onGround ? groundY - h : player.y;
  return {{ x: player.x, y, w: player.size, h }};
}}

function jump() {{
  if (isGuideOpen) return; // 안내 창이 열려있으면 게임 입력 무시
  if (state === "READY" || state === "DEAD") {{
    if (state === "DEAD") attempts++;
    resetStage(true);
    state = "PLAY";
  }} else if (state === "CLEAR") {{
    stageIdx++;
    resetStage(false);
    state = "PLAY";
  }} else if (state === "ALL_CLEAR") {{
    stageIdx = 0;
    resetStage(false);
    state = "PLAY";
  }} else if (state === "PLAY" && player.onGround) {{
    player.ducking = false;
    player.vy = player.jumpPower;
    player.onGround = false;
  }}
}}

function collide(p, o) {{
  const pad = 3;
  return (
    p.x + pad < o.x + o.w - pad &&
    p.x + p.w - pad > o.x + pad &&
    p.y + pad < o.y + o.h - pad &&
    p.y + p.h - pad > o.y + pad
  );
}}

function update() {{
  tick++;
  if (shake > 0) shake *= 0.85;
  if (state !== "PLAY" || isGuideOpen) return;
  const s = STAGES[stageIdx];

  player.vy += player.gravity;
  if (player.ducking && !player.onGround) {{
    player.vy += 1.4;
  }}
  player.y += player.vy;

  if (player.y >= groundY - player.size) {{
    player.y = groundY - player.size;
    player.vy = 0;
    player.onGround = true;
    player.angle = Math.round(player.angle / (Math.PI / 2)) * (Math.PI / 2);
  }} else {{
    player.angle += 0.19;
  }}

  distance += s.speed * 0.25;
  nextSpawn -= s.speed;
  if (nextSpawn <= 0) spawnObstacle();

  const pBox = playerBox();
  for (let i = obstacles.length - 1; i >= 0; i--) {{
    const o = obstacles[i];
    o.x -= s.speed;
    if (o.type === "moving") {{
      o.y = o.baseY + Math.sin(tick * 0.12 + o.phase) * 32;
    }}
    if (collide(pBox, o)) {{
      state = "DEAD";
      shake = 14;
    }}
    if (o.x + o.w < -40) obstacles.splice(i, 1);
  }}

  if (distance >= s.goal) {{
    state = stageIdx < STAGES.length - 1 ? "CLEAR" : "ALL_CLEAR";
  }}
  updateHUD();
}}

function draw() {{
  const s = STAGES[stageIdx];
  ctx.save();
  if (shake > 0.5) {{
    ctx.translate((Math.random() - 0.5) * shake, (Math.random() - 0.5) * shake);
  }}

  const grad = ctx.createLinearGradient(0, 0, 0, groundY);
  grad.addColorStop(0, s.bgTop);
  grad.addColorStop(1, s.bgBottom);
  ctx.fillStyle = grad;
  ctx.fillRect(0, 0, canvas.width, groundY);

  ctx.strokeStyle = "rgba(255,255,255,0.12)";
  ctx.lineWidth = 2;
  for (let i = 0; i < 6; i++) {{
    const lx = canvas.width - ((tick * s.speed * 0.6 + i * 140) % (canvas.width + 140));
    ctx.beginPath();
    ctx.moveTo(lx, 40 + i * 35);
    ctx.lineTo(lx + 45, 40 + i * 35);
    ctx.stroke();
  }}

  ctx.fillStyle = s.ground;
  ctx.fillRect(0, groundY, canvas.width, canvas.height - groundY);

  for (const o of obstacles) {{
    ctx.fillStyle = o.type === "fly" ? "#ffbe0b" : (o.type === "moving" ? "#a855f7" : s.obstacle);
    if (o.type === "spike") {{
      ctx.beginPath();
      ctx.moveTo(o.x, o.y + o.h);
      ctx.lineTo(o.x + o.w / 2, o.y);
      ctx.lineTo(o.x + o.w, o.y + o.h);
      ctx.closePath();
      ctx.fill();
    }} else {{
      ctx.fillRect(o.x, o.y, o.w, o.h);
      ctx.strokeStyle = "rgba(255,255,255,0.45)";
      ctx.lineWidth = 2;
      ctx.strokeRect(o.x, o.y, o.w, o.h);
    }}
  }}

  const pBox = playerBox();
  ctx.save();
  ctx.translate(pBox.x + pBox.w / 2, pBox.y + pBox.h / 2);
  if (!player.onGround) ctx.rotate(player.angle);
  ctx.fillStyle = s.player;
  ctx.fillRect(-pBox.w / 2, -pBox.h / 2, pBox.w, pBox.h);
  ctx.strokeStyle = "#fff";
  ctx.lineWidth = 3;
  ctx.strokeRect(-pBox.w / 2, -pBox.h / 2, pBox.w, pBox.h);
  ctx.restore();

  if (state !== "PLAY" && !isGuideOpen) {{
    ctx.fillStyle = "rgba(0,0,0,0.52)";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = "#fff";
    ctx.textAlign = "center";
    ctx.font = "bold 28px 'Malgun Gothic', sans-serif";

    let title = "";
    let sub = "스페이스바 / 오른쪽 터치로 시작";
    if (state === "READY") {{
      title = `🔥 ${{s.name}} STAGE`;
    }} else if (state === "DEAD") {{
      title = "💀 탈락! 너무 느렸어요";
      sub = "스페이스바 / 터치로 즉시 재도전";
    }} else if (state === "CLEAR") {{
      title = `⚡ ${{s.name}} 돌파! 다음은 더 빨라요`;
      sub = "터치해서 다음 단계로";
    }} else if (state === "ALL_CLEAR") {{
      title = "👑 하드코어 올 클리어! 괴물인데요?";
      sub = "터치해서 처음부터 다시하기";
    }}
    ctx.fillText(title, canvas.width / 2, canvas.height / 2 - 10);
    ctx.font = "16px 'Malgun Gothic', sans-serif";
    ctx.fillText(sub, canvas.width / 2, canvas.height / 2 + 26);
  }}
  ctx.restore();
}}

function loop() {{
  update();
  draw();
  requestAnimationFrame(loop);
}}

// 조작법 모달 열기/닫기
openHelpBtn.addEventListener("click", () => {{
  isGuideOpen = true;
  guideModal.classList.remove("hidden");
}});

closeHelpBtn.addEventListener("click", () => {{
  isGuideOpen = false;
  guideModal.classList.add("hidden");
}});

window.addEventListener("keydown", (e) => {{
  if (isGuideOpen) return;
  if (e.code === "Space" || e.code === "ArrowUp") {{
    e.preventDefault();
    jump();
  }} else if (e.code === "ArrowDown" || e.code === "KeyS") {{
    e.preventDefault();
    player.ducking = true;
  }}
}});
window.addEventListener("keyup", (e) => {{
  if (e.code === "ArrowDown" || e.code === "KeyS") {{
    player.ducking = false;
  }}
}});

canvas.addEventListener("pointerdown", (e) => {{
  if (isGuideOpen) return;
  e.preventDefault();
  const rect = canvas.getBoundingClientRect();
  const x = e.clientX - rect.left;
  if (state === "PLAY" && x < rect.width * 0.4) {{
    player.ducking = true;
  }} else {{
    jump();
  }}
}});
canvas.addEventListener("pointerup", () => {{
  player.ducking = false;
}});

resetStage(false);
loop();
</script>
</body>
</html>
"""

components.html(game_html, height=390)
