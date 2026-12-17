"""클립스튜디오 스타일 미니 드로잉 & 원고 테두리 스케치 캔버스."""
import streamlit.components.v1 as components

CSP_CANVAS_HTML = r"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<style>
*{box-sizing:border-box;margin:0;padding:0;font-family:'Segoe UI',sans-serif}
body{background:#2B2B2E;color:#E6E6EB;padding:8px}
.bar{display:flex;align-items:center;gap:6px;flex-wrap:wrap;background:#343438;padding:6px 8px;border:1px solid #1F1F22;border-radius:4px;margin-bottom:6px}
.btn{background:#45454C;color:#F0F0F5;border:1px solid #5A5A64;border-radius:3px;padding:4px 9px;font-size:11px;font-weight:700;cursor:pointer}
.btn.on{background:#4A90E2;border-color:#72B0F5;color:#fff}
.btn.dl{background:#f68d1f;border-color:#ffb76b;color:#fff;margin-left:auto}
label{font-size:11px;color:#B8B8C4;display:inline-flex;align-items:center;gap:4px}
canvas{display:block;width:100%;height:300px;background:#fff;border:2px solid #1B1B1E;cursor:crosshair;border-radius:2px}
</style></head><body>
<div class="bar">
  <button class="btn on" id="tPen">✏️ 펜</button>
  <button class="btn" id="tRect">⬜ 원고 테두리</button>
  <button class="btn" id="tErase">🧽 지우개</button>
  <label>색 <input type="color" id="col" value="#1E1B2E"></label>
  <label>굵기 <input type="range" id="sz" min="1" max="24" value="4" style="width:70px"></label>
  <button class="btn" id="clr">초기화</button>
  <button class="btn dl" id="save">스케치 PNG 저장</button>
</div>
<canvas id="cv" width="800" height="360"></canvas>
<script>
const cv=document.getElementById('cv'),ctx=cv.getContext('2d');
let tool='pen',draw=false,sx=0,sy=0,snap=null;
const btns={pen:tPen,rect:tRect,erase:tErase};
function setTool(t){tool=t;Object.entries(btns).forEach(([k,b])=>b.classList.toggle('on',k===t))}
tPen.onclick=()=>setTool('pen');tRect.onclick=()=>setTool('rect');tErase.onclick=()=>setTool('erase');
clr.onclick=()=>ctx.clearRect(0,0,cv.width,cv.height);
save.onclick=()=>{const a=document.createElement('a');a.download='csp_sketch_layer.png';a.href=cv.toDataURL('image/png');a.click()};
function pos(e){const r=cv.getBoundingClientRect();return [(e.clientX-r.left)*cv.width/r.width,(e.clientY-r.top)*cv.height/r.height]}
cv.onpointerdown=e=>{draw=true;[sx,sy]=pos(e);cv.setPointerCapture(e.pointerId);
  if(tool==='rect'){snap=ctx.getImageData(0,0,cv.width,cv.height)}
  else{ctx.beginPath();ctx.moveTo(sx,sy)}};
cv.onpointermove=e=>{if(!draw)return;const [x,y]=pos(e);
  ctx.lineWidth=+sz.value;ctx.lineCap='round';ctx.lineJoin='round';
  if(tool==='rect'){ctx.putImageData(snap,0,0);ctx.strokeStyle=col.value;ctx.strokeRect(sx,sy,x-sx,y-sy)}
  else{ctx.globalCompositeOperation=tool==='erase'?'destination-out':'source-over';
    ctx.strokeStyle=col.value;ctx.lineTo(x,y);ctx.stroke();ctx.globalCompositeOperation='source-over'}};
cv.onpointerup=()=>{draw=false;snap=null};
</script></body></html>"""


def render_csp_canvas(height: int = 365) -> None:
    components.html(CSP_CANVAS_HTML, height=height)
