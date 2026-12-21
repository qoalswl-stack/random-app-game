import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="MISA - 학교 런 게임", page_icon="🏫", layout="centered")

st.title("🏫 MISA")

selected_stage = st.sidebar.selectbox(
    "맵(난이도) 선택",
    ["EASY - 학교 농구장", "NORMAL - 학교 복도", "HARD - 학교 교실"],
    index=0
)
stage_index = {
    "EASY - 학교 농구장": 0,
    "NORMAL - 학교 복도": 1,
    "HARD - 학교 교실": 2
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
  .hud {{
    width: 100%;
    max-width: 740px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 8px;
    font-weight: bold;
    font-size: 14px;
    color: #222;
    gap: 8px;
    flex-wrap: wrap;
  }}
  .score-box {{
    display: flex;
    gap: 12px;
    align-items: center;
  }}
  .badge {{
    background: #1f2937;
    color: #fff;
    padding: 4px 10px;
    border-radius: 8px;
    font-size: 13px;
  }}
  .help-btn {{
    background: #374151;
    color: #fff;
    border: none;
    border-radius: 8px;
    padding: 5px 10px;
    font-size: 12px;
    font-weight: bold;
    cursor: pointer;
  }}
  .help-btn:hover {{ background: #111827; }}

  .game-wrapper {{
    position: relative;
    width: 100%;
    max-width: 740px;
  }}
  canvas {{
    border-radius: 14px;
    box-shadow: 0 10px 26px rgba(0,0,0,0.22);
    cursor: pointer;
    width: 100%;
    display: block;
  }}

  /* 조작법 & 캐릭터 선택 모달 */
  .modal-overlay {{
    position: absolute;
    inset: 0;
    background: rgba(15, 23, 42, 0.88);
    border-radius: 14px;
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 14px;
    z-index: 10;
  }}
  .modal-overlay.hidden {{ display: none; }}
  .modal-box {{
    background: #ffffff;
    color: #1f2937;
    width: 100%;
    max-width: 580px;
    border-radius: 14px;
    padding: 16px 18px;
    box-shadow: 0 12px 30px rgba(0,0,0,0.35);
    text-align: center;
  }}
  .modal-box h2 {{
    font-size: 20px;
    margin-bottom: 10px;
    color: #0f172a;
  }}
  .char-title {{
    font-size: 13px;
    font-weight: bold;
    margin-bottom: 6px;
    color: #334155;
  }}
  .char-grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    margin-bottom: 12px;
  }}
  .char-card {{
    border: 2px solid #cbd5e1;
    border-radius: 10px;
    padding: 8px 4px;
    cursor: pointer;
    background: #f8fafc;
    transition: all 0.15s;
    font-size: 12px;
    font-weight: bold;
  }}
  .char-card:hover {{ border-color: #60a5fa; }}
  .char-card.selected {{
    border-color: #2563eb;
    background: #eff6ff;
    box-shadow: 0 0 0 2px rgba(37,99,235,0.2);
  }}
  .char-emoji {{ font-size: 24px; margin-bottom: 3px; }}
  .controls-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    margin-bottom: 10px;
    text-align: left;
  }}
  .ctrl-card {{
    background: #f1f5f9;
    border-radius: 8px;
    padding: 8px 10px;
    font-size: 12px;
    line-height: 1.45;
  }}
  .key {{
    display: inline-block;
    background: #fff;
    border: 1px solid #cbd5e1;
    border-radius: 4px;
    padding: 0 5px;
    font-weight: bold;
    font-size: 11px;
  }}
  .start-btn {{
    background: linear-gradient(90deg, #2563eb, #0ea5e9);
    color: #fff;
    border: none;
    border-radius: 10px;
    padding: 9px 26px;
    font-size: 15px;
    font-weight: bold;
    cursor: pointer;
  }}
  .start-btn:hover {{ filter: brightness(1.06); }}
</style>
</head>
<body>
  <div class="hud">
    <span class="badge" id="stageLabel">EASY · 농구장</span>
    <div class="score-box">
      <span id="scoreLabel">거리: 0m</span>
      <span id="bestLabel" style="color:#d97706;">최고: 0m</span>
    </div>
    <button class="help-btn" id="openHelpBtn">⚙️ 캐릭터 / 조작법</button>
  </div>

  <div class="game-wrapper">
    <canvas id="game" width="740" height="330"></canvas>

    <!-- 캐릭터 선택 & 조작법 안내 창 -->
    <div class="modal-overlay" id="guideModal">
      <div class="modal-box">
        <h2>🏫 MISA - 캐릭터 & 조작법</h2>
        <div class="char-title">교복 캐릭터 선택 (남2 / 여2)</div>
        <div class="char-grid" id="charGrid">
          <div class="char-card selected" data-char="0">
            <div class="char-emoji">👦</div>
            <div>민준 (남1)</div>
            <div style="font-size:10px;color:#64748b;">교복 · 안경</div>
          </div>
          <div class="char-card" data-char="1">
            <div class="char-emoji">🧑</div>
            <div>도윤 (남2)</div>
            <div style="font-size:10px;color:#64748b;">교복 · 넥타이</div>
          </div>
          <div class="char-card" data-char="2">
            <div class="char-emoji">👧</div>
            <div>서연 (여1)</div>
            <div style="font-size:10px;color:#64748b;">교복 · 단발</div>
          </div>
          <div class="char-card" data-char="3">
            <div class="char-emoji">👩</div>
            <div>지우 (여2)</div>
            <div style="font-size:10px;color:#64748b;">교복 · 포니테일</div>
          </div>
        </div>

        <div class="controls-grid">
          <div class="ctrl-card">
            <b>⬆️ 점프</b><br>
            PC: <span class="key">Space</span> / <span class="key">↑</span><br>
            폰: 화면 <b>오른쪽</b> 터치
          </div>
          <div class="ctrl-card">
            <b>⬇️ 숙이기 (피하기)</b><br>
            PC: <span class="key">↓</span> / <span class="key">S</span> (길게)<br>
            폰: 화면 <b>왼쪽</b> 길게 터치
          </div>
        </div>
        <div style="font-size:11.5px;color:#475569;margin-bottom:12px;">
          무제한 모드! <b>새, 날아오는 프린트물, 교실 TV</b>는 숙여서 피하고 나머지는 점프하세요.
        </div>
        <button class="start-btn" id="closeHelpBtn">시작하기 🚀</button>
      </div>
    </div>
  </div>

<script>
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
const stageLabel = document.getElementById("stageLabel");
const scoreLabel = document.getElementById("scoreLabel");
const bestLabel = document.getElementById("bestLabel");
const guideModal = document.getElementById("guideModal");
const openHelpBtn = document.getElementById("openHelpBtn");
const closeHelpBtn = document.getElementById("closeHelpBtn");

const CHARS = [
  {{ name: "민준", gender: "M", hair: "#1f2937", skin: "#fcd5b5", blazer: "#1e3a8a", tie: "#dc2626", glasses: true, ponytail: false, bob: false }},
  {{ name: "도윤", gender: "M", hair: "#3b2f2f", skin: "#f9c9a8", blazer: "#111827", tie: "#2563eb", glasses: false, ponytail: false, bob: false }},
  {{ name: "서연", gender: "F", hair: "#271c19", skin: "#fde0c8", blazer: "#1e3a8a", tie: "#e11d48", glasses: false, ponytail: false, bob: true }},
  {{ name: "지우", gender: "F", hair: "#4a2c2a", skin: "#fce0c5", blazer: "#312e81", tie: "#f59e0b", glasses: false, ponytail: true, bob: false }}
];

const STAGES = [
  {{ name: "EASY · 농구장", baseSpeed: 4.8, maxSpeed: 7.4, minGap: 250, maxGap: 370 }},
  {{ name: "NORMAL · 복도", baseSpeed: 5.8, maxSpeed: 8.8, minGap: 235, maxGap: 345 }},
  {{ name: "HARD · 교실",   baseSpeed: 6.6, maxSpeed: 9.8, minGap: 225, maxGap: 325 }}
];

let stageIdx = {stage_index};
let charIdx = 0;
let state = "READY"; // READY, PLAY, DEAD
let isGuideOpen = true;
let distance = 0;
let bestScores = [0, 0, 0];
let obstacles = [];
let nextSpawn = 240;
let tick = 0;

const groundY = 266;
const player = {{
  x: 110, y: groundY - 58, w: 32, h: 58,
  vy: 0, gravity: 0.72, jumpPower: -13.2,
  onGround: true, ducking: false
}};

// 캐릭터 선택 이벤트
document.querySelectorAll(".char-card").forEach(card => {{
  card.addEventListener("click", () => {{
    document.querySelectorAll(".char-card").forEach(c => c.classList.remove("selected"));
    card.classList.add("selected");
    charIdx = parseInt(card.dataset.char);
  }});
}});

function currentSpeed() {{
  const s = STAGES[stageIdx];
  return Math.min(s.maxSpeed, s.baseSpeed + distance * 0.0012);
}}

function resetGame() {{
  distance = 0;
  obstacles = [];
  nextSpawn = 250;
  player.y = groundY - player.h;
  player.vy = 0;
  player.onGround = true;
  player.ducking = false;
  updateHUD();
}}

function updateHUD() {{
  stageLabel.textContent = STAGES[stageIdx].name;
  scoreLabel.textContent = `거리: ${{Math.floor(distance)}}m`;
  bestLabel.textContent = `최고: ${{Math.floor(bestScores[stageIdx])}}m`;
}}

function spawnObstacle() {{
  const baseX = canvas.width + 40;
  const r = Math.random();

  if (stageIdx === 0) {{
    // EASY: 농구공, 다양한 꼬깔콘, 새
    if (r < 0.28) {{
      obstacles.push({{ type: "ball", x: baseX, y: groundY - 32, w: 32, h: 32, rot: 0 }});
    }} else if (r < 0.56) {{
      obstacles.push({{ type: "cone", x: baseX, y: groundY - 38, w: 28, h: 38, color: "#f97316" }});
    }} else if (r < 0.78) {{
      obstacles.push({{ type: "cone", x: baseX, y: groundY - 34, w: 26, h: 34, color: "#eab308" }});
      obstacles.push({{ type: "cone", x: baseX + 28, y: groundY - 34, w: 26, h: 34, color: "#ef4444" }});
    }} else {{
      obstacles.push({{ type: "bird", x: baseX, y: groundY - 68, w: 38, h: 24 }});
    }}
  }} else if (stageIdx === 1) {{
    // NORMAL: 프린트물(공중), 책 더미, 친구
    if (r < 0.34) {{
      obstacles.push({{ type: "paper", x: baseX, y: groundY - 66, w: 34, h: 22 }});
    }} else if (r < 0.68) {{
      obstacles.push({{ type: "books", x: baseX, y: groundY - 40, w: 38, h: 40 }});
    }} else {{
      obstacles.push({{ type: "friend", x: baseX, y: groundY - 52, w: 28, h: 52 }});
    }}
  }} else {{
    // HARD: 책상, TV(공중), 사물함
    if (r < 0.34) {{
      obstacles.push({{ type: "desk", x: baseX, y: groundY - 42, w: 50, h: 42 }});
    }} else if (r < 0.66) {{
      obstacles.push({{ type: "tv", x: baseX, y: groundY - 76, w: 56, h: 34 }});
    }} else {{
      obstacles.push({{ type: "locker", x: baseX, y: groundY - 56, w: 32, h: 56 }});
    }}
  }}

  const s = STAGES[stageIdx];
  nextSpawn = s.minGap + Math.random() * (s.maxGap - s.minGap);
}}

function playerBox() {{
  const duck = player.ducking && player.onGround;
  const h = duck ? 34 : player.h;
  const y = duck ? groundY - h : player.y;
  return {{ x: player.x, y, w: player.w, h, duck }};
}}

function jump() {{
  if (isGuideOpen) return;
  if (state === "READY" || state === "DEAD") {{
    resetGame();
    state = "PLAY";
  }} else if (state === "PLAY" && player.onGround) {{
    player.ducking = false;
    player.vy = player.jumpPower;
    player.onGround = false;
  }}
}}

function collide(p, o) {{
  const pad = 6; // 판정을 넉넉하게 해서 스트레스 줄임
  return (
    p.x + pad < o.x + o.w - pad &&
    p.x + p.w - pad > o.x + pad &&
    p.y + pad < o.y + o.h - pad &&
    p.y + p.h - pad > o.y + pad
  );
}}

function update() {{
  tick++;
  if (state !== "PLAY" || isGuideOpen) return;
  const spd = currentSpeed();

  player.vy += player.gravity;
  if (player.ducking && !player.onGround) player.vy += 1.0;
  player.y += player.vy;
  if (player.y >= groundY - player.h) {{
    player.y = groundY - player.h;
    player.vy = 0;
    player.onGround = true;
  }}

  distance += spd * 0.22;
  if (distance > bestScores[stageIdx]) bestScores[stageIdx] = distance;

  nextSpawn -= spd;
  if (nextSpawn <= 0) spawnObstacle();

  const pBox = playerBox();
  for (let i = obstacles.length - 1; i >= 0; i--) {{
    const o = obstacles[i];
    o.x -= spd;
    if (o.type === "ball") o.rot -= 0.16;
    if (collide(pBox, o)) {{
      state = "DEAD";
    }}
    if (o.x + o.w < -60) obstacles.splice(i, 1);
  }}
  updateHUD();
}}

// === 배경 그리기 ===
function drawBackground() {{
  const scroll = (tick * (state === "PLAY" ? currentSpeed() * 0.45 : 1)) % 220;

  if (stageIdx === 0) {{
    // EASY: 학교 농구장
    const g = ctx.createLinearGradient(0, 0, 0, groundY);
    g.addColorStop(0, "#60a5fa");
    g.addColorStop(1, "#dbeafe");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, canvas.width, groundY);

    // 구름
    ctx.fillStyle = "rgba(255,255,255,0.85)";
    for (let i = 0; i < 4; i++) {{
      const cx = (i * 220 + 60 - scroll * 0.4 + canvas.width * 2) % (canvas.width + 120) - 60;
      ctx.beginPath();
      ctx.arc(cx, 62 + (i % 2) * 18, 20, 0, Math.PI * 2);
      ctx.arc(cx + 22, 58 + (i % 2) * 18, 24, 0, Math.PI * 2);
      ctx.arc(cx + 44, 64 + (i % 2) * 18, 18, 0, Math.PI * 2);
      ctx.fill();
    }}

    // 멀리 있는 농구골대
    for (let x = -scroll; x < canvas.width + 220; x += 360) {{
      ctx.fillStyle = "#475569";
      ctx.fillRect(x + 120, groundY - 120, 8, 120);
      ctx.fillStyle = "#ffffff";
      ctx.strokeStyle = "#ef4444";
      ctx.lineWidth = 3;
      ctx.fillRect(x + 102, groundY - 145, 44, 30);
      ctx.strokeRect(x + 102, groundY - 145, 44, 30);
      ctx.strokeStyle = "#f97316";
      ctx.beginPath();
      ctx.moveTo(x + 114, groundY - 115);
      ctx.lineTo(x + 134, groundY - 115);
      ctx.stroke();
    }}

    // 농구장 코트 바닥
    ctx.fillStyle = "#c2410c";
    ctx.fillRect(0, groundY, canvas.width, canvas.height - groundY);
    ctx.fillStyle = "#fb923c";
    ctx.fillRect(0, groundY, canvas.width, 8);
    ctx.strokeStyle = "#ffffff";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(0, groundY + 34);
    ctx.lineTo(canvas.width, groundY + 34);
    ctx.stroke();

  }} else if (stageIdx === 1) {{
    // NORMAL: 학교 복도
    ctx.fillStyle = "#fef3c7";
    ctx.fillRect(0, 0, canvas.width, groundY);
    ctx.fillStyle = "#fde68a";
    ctx.fillRect(0, groundY - 95, canvas.width, 95);

    // 복도 창문 & 사물함 반복
    for (let x = -scroll; x < canvas.width + 220; x += 220) {{
      ctx.fillStyle = "#bae6fd";
      ctx.strokeStyle = "#92400e";
      ctx.lineWidth = 4;
      ctx.fillRect(x + 25, 45, 90, 88);
      ctx.strokeRect(x + 25, 45, 90, 88);
      ctx.beginPath();
      ctx.moveTo(x + 70, 45);
      ctx.lineTo(x + 70, 133);
      ctx.stroke();

      // 벽 사물함
      ctx.fillStyle = "#64748b";
      ctx.fillRect(x + 145, groundY - 82, 55, 82);
      ctx.strokeStyle = "#475569";
      ctx.lineWidth = 2;
      ctx.strokeRect(x + 145, groundY - 82, 55, 82);
    }}

    // 복도 바닥 타일
    ctx.fillStyle = "#e2e8f0";
    ctx.fillRect(0, groundY, canvas.width, canvas.height - groundY);
    ctx.fillStyle = "#94a3b8";
    ctx.fillRect(0, groundY, canvas.width, 6);

  }} else {{
    // HARD: 학교 교실
    ctx.fillStyle = "#f1f5f9";
    ctx.fillRect(0, 0, canvas.width, groundY);

    // 칠판 반복
    for (let x = -scroll; x < canvas.width + 320; x += 360) {{
      ctx.fillStyle = "#14532d";
      ctx.strokeStyle = "#78350f";
      ctx.lineWidth = 6;
      ctx.fillRect(x + 40, 52, 180, 96);
      ctx.strokeRect(x + 40, 52, 180, 96);

      // 분필 글씨 느낌
      ctx.fillStyle = "rgba(255,255,255,0.5)";
      ctx.fillRect(x + 60, 74, 90, 5);
      ctx.fillRect(x + 60, 90, 120, 4);
      ctx.fillRect(x + 60, 106, 70, 4);

      // 교실 시계
      ctx.fillStyle = "#fff";
      ctx.strokeStyle = "#334155";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.arc(x + 275, 58, 16, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
    }}

    // 교실 마루 바닥
    ctx.fillStyle = "#d97706";
    ctx.fillRect(0, groundY, canvas.width, canvas.height - groundY);
    ctx.fillStyle = "#b45309";
    ctx.fillRect(0, groundY, canvas.width, 6);
  }}
}}

// === 교복 캐릭터 그리기 ===
function drawPlayer() {{
  const c = CHARS[charIdx];
  const p = playerBox();
  const legSwing = player.onGround && state === "PLAY" ? Math.sin(tick * 0.35) * 6 : 0;

  ctx.save();
  ctx.translate(p.x + p.w / 2, p.y);

  const headY = p.duck ? 8 : 11;
  const bodyTop = p.duck ? 16 : 22;

  // 다리
  ctx.strokeStyle = "#1f2937";
  ctx.lineWidth = 5;
  ctx.beginPath();
  ctx.moveTo(-5, p.h - 14);
  ctx.lineTo(-5 + legSwing, p.h);
  ctx.moveTo(5, p.h - 14);
  ctx.lineTo(5 - legSwing, p.h);
  ctx.stroke();

  // 치마 또는 바지
  ctx.fillStyle = c.blazer;
  if (c.gender === "F") {{
    ctx.beginPath();
    ctx.moveTo(-10, p.h - 18);
    ctx.lineTo(10, p.h - 18);
    ctx.lineTo(13, p.h - 10);
    ctx.lineTo(-13, p.h - 10);
    ctx.closePath();
    ctx.fill();
  }} else {{
    ctx.fillRect(-9, p.h - 18, 18, 8);
  }}

  // 교복 상의(마이) & 흰 셔츠 + 넥타이
  ctx.fillStyle = c.blazer;
  ctx.fillRect(-11, bodyTop, 22, 18);
  ctx.fillStyle = "#fff";
  ctx.fillRect(-4, bodyTop, 8, 10);
  ctx.fillStyle = c.tie;
  ctx.fillRect(-2, bodyTop + 2, 4, 10);

  // 머리 (뒷머리: 포니테일/단발)
  if (c.ponytail) {{
    ctx.fillStyle = c.hair;
    ctx.beginPath();
    ctx.arc(-13, headY + 2, 6, 0, Math.PI * 2);
    ctx.fill();
  }}
  if (c.bob) {{
    ctx.fillStyle = c.hair;
    ctx.fillRect(-12, headY - 2, 24, 14);
  }}

  // 얼굴
  ctx.fillStyle = c.skin;
  ctx.beginPath();
  ctx.arc(0, headY, 10, 0, Math.PI * 2);
  ctx.fill();

  // 앞머리
  ctx.fillStyle = c.hair;
  ctx.beginPath();
  ctx.arc(0, headY - 2, 10.5, Math.PI, Math.PI * 2);
  ctx.fill();

  // 눈 / 안경
  ctx.fillStyle = "#111";
  ctx.fillRect(2, headY - 1, 2.5, 2.5);
  if (c.glasses) {{
    ctx.strokeStyle = "#111";
    ctx.lineWidth = 1.5;
    ctx.strokeRect(0, headY - 3, 7, 6);
  }}

  ctx.restore();
}}

// === 장애물 그리기 ===
function drawObstacles() {{
  for (const o of obstacles) {{
    if (o.type === "ball") {{
      ctx.save();
      ctx.translate(o.x + o.w / 2, o.y + o.h / 2);
      ctx.rotate(o.rot);
      ctx.fillStyle = "#f97316";
      ctx.beginPath();
      ctx.arc(0, 0, o.w / 2, 0, Math.PI * 2);
      ctx.fill();
      ctx.strokeStyle = "#431407";
      ctx.lineWidth = 2;
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(-o.w / 2, 0); ctx.lineTo(o.w / 2, 0);
      ctx.moveTo(0, -o.h / 2); ctx.lineTo(0, o.h / 2);
      ctx.stroke();
      ctx.restore();

    }} else if (o.type === "cone") {{
      ctx.fillStyle = o.color;
      ctx.beginPath();
      ctx.moveTo(o.x + 2, o.y + o.h - 4);
      ctx.lineTo(o.x + o.w / 2, o.y);
      ctx.lineTo(o.x + o.w - 2, o.y + o.h - 4);
      ctx.closePath();
      ctx.fill();
      // 흰 반사띠
      ctx.fillStyle = "#fff";
      ctx.fillRect(o.x + 8, o.y + o.h * 0.48, o.w - 16, 5);
      // 받침
      ctx.fillStyle = "#1f2937";
      ctx.fillRect(o.x - 2, o.y + o.h - 5, o.w + 4, 5);

    }} else if (o.type === "bird") {{
      const wing = Math.sin(tick * 0.28) * 8;
      ctx.fillStyle = "#334155";
      ctx.beginPath();
      ctx.ellipse(o.x + 19, o.y + 12, 16, 8, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.strokeStyle = "#0f172a";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(o.x + 14, o.y + 10);
      ctx.lineTo(o.x + 22, o.y + 2 + wing);
      ctx.stroke();

    }} else if (o.type === "paper") {{
      ctx.fillStyle = "#ffffff";
      ctx.strokeStyle = "#94a3b8";
      ctx.lineWidth = 2;
      ctx.fillRect(o.x, o.y, o.w, o.h);
      ctx.strokeRect(o.x, o.y, o.w, o.h);
      ctx.fillStyle = "#64748b";
      ctx.fillRect(o.x + 5, o.y + 6, o.w - 10, 2);
      ctx.fillRect(o.x + 5, o.y + 12, o.w - 14, 2);

    }} else if (o.type === "books") {{
      const colors = ["#ef4444", "#3b82f6", "#10b981"];
      for (let i = 0; i < 3; i++) {{
        ctx.fillStyle = colors[i];
        ctx.fillRect(o.x + (i % 2) * 3, o.y + o.h - (i + 1) * 13, o.w - 4, 12);
        ctx.fillStyle = "#fff";
        ctx.fillRect(o.x + 4, o.y + o.h - (i + 1) * 13 + 3, 18, 2);
      }}

    }} else if (o.type === "friend") {{
      // 서 있는 친구 장애물
      ctx.fillStyle = "#475569";
      ctx.fillRect(o.x + 4, o.y + 18, 20, 24);
      ctx.fillStyle = "#1e293b";
      ctx.fillRect(o.x + 6, o.y + 42, 6, 10);
      ctx.fillRect(o.x + 16, o.y + 42, 6, 10);
      ctx.fillStyle = "#fcd5b5";
      ctx.beginPath();
      ctx.arc(o.x + 14, o.y + 10, 9, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#111";
      ctx.beginPath();
      ctx.arc(o.x + 14, o.y + 8, 9, Math.PI, Math.PI * 2);
      ctx.fill();

    }} else if (o.type === "desk") {{
      ctx.fillStyle = "#b45309";
      ctx.fillRect(o.x, o.y, o.w, 10);
      ctx.fillStyle = "#64748b";
      ctx.fillRect(o.x + 5, o.y + 10, 5, o.h - 10);
      ctx.fillRect(o.x + o.w - 10, o.y + 10, 5, o.h - 10);
      ctx.fillStyle = "#d97706";
      ctx.fillRect(o.x + 5, o.y + 10, o.w - 10, 12);

    }} else if (o.type === "tv") {{
      ctx.fillStyle = "#0f172a";
      ctx.fillRect(o.x, o.y, o.w, o.h);
      ctx.fillStyle = "#38bdf8";
      ctx.fillRect(o.x + 4, o.y + 4, o.w - 8, o.h - 8);
      ctx.fillStyle = "#0f172a";
      ctx.fillRect(o.x + o.w / 2 - 4, o.y - 16, 8, 16);

    }} else if (o.type === "locker") {{
      ctx.fillStyle = "#3b82f6";
      ctx.fillRect(o.x, o.y, o.w, o.h);
      ctx.strokeStyle = "#1d4ed8";
      ctx.lineWidth = 2;
      ctx.strokeRect(o.x, o.y, o.w, o.h);
      ctx.fillStyle = "#1e3a8a";
      ctx.fillRect(o.x + 6, o.y + 8, o.w - 12, 3);
      ctx.fillRect(o.x + 6, o.y + 14, o.w - 12, 3);
      ctx.fillStyle = "#facc15";
      ctx.fillRect(o.x + o.w - 9, o.y + o.h / 2, 4, 6);
    }}
  }}
}}

function draw() {{
  drawBackground();
  drawObstacles();
  drawPlayer();

  if (state !== "PLAY" && !isGuideOpen) {{
    ctx.fillStyle = "rgba(15,23,42,0.48)";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = "#fff";
    ctx.textAlign = "center";
    ctx.font = "bold 26px 'Malgun Gothic', sans-serif";
    if (state === "READY") {{
      ctx.fillText(`MISA - ${{STAGES[stageIdx].name}}`, canvas.width / 2, canvas.height / 2 - 10);
      ctx.font = "15px 'Malgun Gothic', sans-serif";
      ctx.fillText("스페이스바 / 오른쪽 터치로 출발!", canvas.width / 2, canvas.height / 2 + 22);
    }} else {{
      ctx.fillText(`앗! 부딪혔어요! (${{Math.floor(distance)}}m)`, canvas.width / 2, canvas.height / 2 - 10);
      ctx.font = "15px 'Malgun Gothic', sans-serif";
      ctx.fillText("스페이스바 / 터치로 바로 다시 도전", canvas.width / 2, canvas.height / 2 + 22);
    }}
  }}
}}

function loop() {{
  update();
  draw();
  requestAnimationFrame(loop);
}}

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
  if (e.code === "ArrowDown" || e.code === "KeyS") player.ducking = false;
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
canvas.addEventListener("pointerup", () => {{ player.ducking = false; }});

resetGame();
loop();
</script>
</body>
</html>
"""

components.html(game_html, height=400)
