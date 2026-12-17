"""메인(랜딩) 화면: Nintendo.com (2001) 콘솔 크롬 + 거대 웹툰 세계관 배경 + 등축(Isometric) 2.5D 모션 그래픽."""
from __future__ import annotations

import base64
from pathlib import Path

import streamlit.components.v1 as components

_HERO_BG = Path(__file__).resolve().parents[1] / "assets" / "bg" / "hero_world.jpg"


def _bg_data_uri(path: Path) -> str:
    if not path.exists():
        return ""
    return "data:image/jpeg;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


HERO_HTML = r"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Do+Hyeon&family=Jua&family=Silkscreen:wght@400;700&display=swap">
<style>
@font-face{font-family:'DungGeunMo';src:url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_six@1.2/DungGeunMo.woff') format('woff')}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;background:transparent;font-family:'Jua','Do Hyeon','DungGeunMo',sans-serif;color:#21242e;overflow:hidden}
.shell{height:100%;display:flex;flex-direction:column;background:#7a8aba;
  border-top:2px solid #9fbee7;border-left:2px solid #9fbee7;
  border-right:3px solid #3d4f97;border-bottom:3px solid #3d4f97;border-radius:6px;overflow:hidden}
.topbar{height:38px;background:radial-gradient(#2c3140 1px,transparent 1px) 0 0/4px 4px,#21242e;
  display:flex;align-items:center;justify-content:space-between;padding:0 14px;border-bottom:2px solid #3d4f97;flex-shrink:0}
.brand-pill{background:#ffffff;color:#e60012;font-family:Silkscreen,Arial Black,sans-serif;font-weight:700;font-size:12px;
  padding:3px 12px;border-radius:999px;border:2px solid #e60012;letter-spacing:.04em}
.navwords{display:flex;gap:14px;font-size:11px;font-weight:700;letter-spacing:.06em;color:#e48600;text-transform:uppercase}
.esrb{background:#ecab37;color:#21242e;font-family:Silkscreen,monospace;font-size:10px;font-weight:700;padding:3px 8px;border-radius:2px}
.substrip{height:24px;background:#9fbee7;border-bottom:2px solid #3d4f97;display:flex;align-items:center;justify-content:space-between;
  padding:0 14px;font-size:10px;font-weight:700;letter-spacing:.06em;color:#21242e;text-transform:uppercase;flex-shrink:0}
.hero{position:relative;flex:1;display:flex;align-items:stretch;gap:10px;padding:12px;min-height:0;
  background:linear-gradient(90deg,rgba(33,36,46,.52) 0%,rgba(32,100,121,.28) 55%,rgba(33,36,46,.42) 100%),url('__HERO_BG__') center/cover no-repeat}
.txt{flex:0 0 43%;background:rgba(172,172,231,0.74);backdrop-filter:blur(5px);padding:20px 20px 16px;display:flex;flex-direction:column;justify-content:center;
  border-top:2px solid #d5d5ff;border-left:2px solid #d5d5ff;border-right:3px solid #3d4f97;border-bottom:3px solid #3d4f97;border-radius:4px}
.kicker{display:inline-block;align-self:flex-start;font-family:Silkscreen,monospace;font-size:10px;letter-spacing:.08em;
  color:#21242e;background:#ecab37;padding:4px 10px;border-radius:2px;border-bottom:2px solid #b57c16;opacity:0;animation:up .5s .15s forwards}
h1{font-family:'Do Hyeon','DungGeunMo',sans-serif;font-size:clamp(26px,3.6vw,44px);line-height:1.12;margin:12px 0 10px;letter-spacing:.01em;color:#ffffff;
  text-shadow:-2px -2px 0 #21242e,2px -2px 0 #21242e,-2px 2px 0 #21242e,2px 2px 0 #21242e,4px 4px 0 #3d4f97}
h1 .w{display:block;opacity:0;transform:translateY(16px);animation:up .6s forwards}
h1 .w:nth-child(1){animation-delay:.3s}h1 .w:nth-child(2){animation-delay:.5s}
h1 em{font-style:normal;color:#ecab37}
p.lede{font-size:12.5px;line-height:1.55;color:#21242e;font-weight:600;background:rgba(255,255,255,0.94);padding:10px 12px;border-radius:4px;
  border-top:2px solid #dedede;border-left:2px solid #dedede;border-right:2px solid #3d4f97;border-bottom:2px solid #3d4f97;
  opacity:0;animation:up .6s .75s forwards}
.chips{display:grid;grid-template-columns:repeat(2,1fr);gap:6px;margin-top:10px}
.chip{font-size:11px;font-weight:700;padding:7px 10px;border-radius:2px;background:#dedede;color:#21242e;
  border-top:2px solid #ffffff;border-left:2px solid #ffffff;border-right:2px solid #3d4f97;border-bottom:2px solid #3d4f97;
  opacity:0;transform:translateY(8px);animation:up .45s forwards}
.chip b{color:#e60012;font-family:Silkscreen,monospace;margin-right:6px}
.chip:nth-child(1){animation-delay:.95s}.chip:nth-child(2){animation-delay:1.08s}
.chip:nth-child(3){animation-delay:1.21s}.chip:nth-child(4){animation-delay:1.34s}
.byok{margin-top:10px;font-size:11px;font-weight:700;color:#ffffff;background:#21242e;display:inline-flex;align-self:flex-start;
  gap:8px;align-items:center;padding:6px 12px;border-radius:2px;border-left:4px solid #f68d1f;opacity:0;animation:up .5s 1.55s forwards}
.stage{flex:1;position:relative;min-width:0;border-radius:4px;overflow:hidden;z-index:2;
  background:radial-gradient(circle at 50% 45%,rgba(32,100,121,0.34) 0%,rgba(20,69,84,0.62) 100%);
  border-top:2px solid #3d4f97;border-left:2px solid #3d4f97;border-right:2px solid #9fbee7;border-bottom:2px solid #9fbee7}
#bgfx{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:1}
.txt{z-index:2}
canvas{position:absolute;inset:0;width:100%;height:100%;cursor:pointer}
.hint{position:absolute;right:12px;top:10px;font-family:Silkscreen,monospace;font-size:10px;color:#ecab37;
  background:#21242ed9;padding:4px 8px;border-radius:2px;border:1px solid #3d4f97}
.corner-tag{position:absolute;left:12px;bottom:10px;font-family:Silkscreen,monospace;font-size:10px;color:#9fbee7;
  background:#21242ed9;padding:4px 8px;border-radius:2px}
@keyframes up{to{opacity:1;transform:none}}
@media(max-width:760px){.hero{flex-direction:column}.txt{flex:none}.navwords{display:none}.chips{display:none}}
@media(prefers-reduced-motion:reduce){*{animation-duration:.01s!important}}
</style></head><body>
<div class="shell">
  <div class="topbar">
    <span class="brand-pill">WEBTOON · OS</span>
    <div class="navwords"><span>01 CUTE</span><span>02 NOIR</span><span>03 ROMANCE</span><span>04 ACTION</span></div>
    <span class="esrb">BYOK SAFE</span>
  </div>
  <div class="substrip">
    <span>CONSOLE STUDIO EDITION · WEBTOON MULTIVERSE ENGINE</span>
    <span>GEMINI API · NO SERVER KEY</span>
  </div>
  <div class="hero">
    <canvas id="bgfx"></canvas>
    <div class="txt">
      <span class="kicker">PRESS START · MULTIVERSE</span>
      <h1><span class="w">기획만 쓰면,</span><span class="w"><em>소설과 웹툰이</em> 자란다</span></h1>
      <p class="lede">판타지 세계관부터 아기자기·느와르·순정·액션까지. 설정집, 웹소설, 대사·효과음, 1000×10000 원고를 콘솔처럼 조립하세요.</p>
      <div class="chips">
        <span class="chip"><b>01</b>아기자기 · 설정집</span>
        <span class="chip"><b>02</b>느와르 · 웹소설</span>
        <span class="chip"><b>03</b>순정 · 대사/효과음</span>
        <span class="chip"><b>04</b>액션 · 1000×10000</span>
      </div>
      <div class="byok">🔑 내 API 키 전용 · 개발자 키 과금 0원</div>
    </div>
    <div class="stage" id="stage">
      <canvas id="c"></canvas>
      <div class="hint">CLICK TO REPLAY</div>
      <div class="corner-tag">WORLD · ISO-30° · 1000×10000</div>
    </div>
  </div>
</div>
<script>
(()=>{
const cv=document.getElementById('c'),ctx=cv.getContext('2d'),stage=document.getElementById('stage');
const N=7;let W,H,dpr,sc,TW,TH,ox,oy,camx=0,camy=0;
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
let t0=performance.now()-(reduce?20000:0),mx=.5,my=.5,tmx=.5,tmy=.5;
function resize(){const r=stage.getBoundingClientRect();dpr=Math.min(2,devicePixelRatio||1);W=r.width;H=r.height;
  cv.width=W*dpr;cv.height=H*dpr;sc=Math.min(W/640,H/520);TW=76*sc;TH=38*sc;ox=W/2;oy=H/2-78*sc;}
addEventListener('resize',resize);resize();
stage.addEventListener('pointermove',e=>{const r=stage.getBoundingClientRect();tmx=(e.clientX-r.left)/r.width;tmy=(e.clientY-r.top)/r.height});
cv.addEventListener('click',()=>{t0=performance.now()});

const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
const eob=x=>{x=clamp(x);const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const P=(x,y,z=0)=>[ox+camx+(x-y)*TW/2, oy+camy+(x+y)*TH/2-z*sc];
function adj(hex,a){const n=parseInt(hex.slice(1),16),r=n>>16,g=(n>>8)&255,b=n&255;
  const f=a>=0?c=>c+(255-c)*a:c=>c*(1+a);return `rgb(${f(r)|0},${f(g)|0},${f(b)|0})`}
function poly(p,fill,stroke){ctx.beginPath();ctx.moveTo(p[0][0],p[0][1]);for(let i=1;i<p.length;i++)ctx.lineTo(p[i][0],p[i][1]);
  ctx.closePath();ctx.fillStyle=fill;ctx.fill();if(stroke){ctx.strokeStyle=stroke;ctx.lineWidth=1.2;ctx.stroke()}}
function box(x,y,z0,w,d,h,base,ta=.28){if(h<=.01)return;
  poly([P(x,y+d,z0),P(x+w,y+d,z0),P(x+w,y+d,z0+h),P(x,y+d,z0+h)],adj(base,-.12),'#21242e55');
  poly([P(x+w,y+d,z0),P(x+w,y,z0),P(x+w,y,z0+h),P(x+w,y+d,z0+h)],adj(base,-.28),'#21242e55');
  poly([P(x,y,z0+h),P(x+w,y,z0+h),P(x+w,y+d,z0+h),P(x,y+d,z0+h)],adj(base,ta),'#21242e55');}

const BLD=[
  {x:1,y:1,h:76,c:'#f68d1f',d:1.5},
  {x:5,y:1,h:96,c:'#ecab37',d:1.85},
  {x:1,y:5,h:66,c:'#9fbee7',d:2.2},
  {x:5,y:5,h:112,c:'#e60012',d:2.55},
  {x:3,y:3,h:142,c:'#7a8aba',d:2.95,big:1}
];
const PANEL=['#9fbee7','#ecab37','#f68d1f','#acace7'];

function drawCircuitBg(t){
  ctx.save();ctx.strokeStyle='rgba(159,190,231,0.16)';ctx.lineWidth=1.2;
  const step=36*sc;
  for(let x=0;x<W;x+=step){ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x,H);ctx.stroke()}
  for(let y=0;y<H;y+=step){ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(W,y);ctx.stroke()}
  for(let i=0;i<6;i++){
    const py=((i*2+1)*step)%H,px=((t*80+i*140)%(W+80))-40;
    ctx.fillStyle=i%2?'#ecab37':'#f68d1f';ctx.fillRect(px,py-2,14,4);
  }
  ctx.restore();
}

function drawBuilding(b,t){
  const dur=b.big?1.1:0.85,g=clamp((t-b.d)/dur);if(g<=0)return;
  const o=.08,bw=.84,hc=b.h*eob(g),bx={x:b.x+o,y:b.y+o};
  box(bx.x,bx.y,0,bw,bw,hc,b.c,.28);
  if(g>.6){
    const rows=Math.floor(b.h/26),wv=.75/rows;
    for(let r=0;r<rows;r++)for(let c=0;c<2;c++){
      const lit=t>b.d+dur+.15+(r*2+c)*.09;
      const z0=(.12+r*wv)*hc,z1=z0+wv*.45*hc;
      poly([P(bx.x+bw*(.16+c*.42),bx.y+bw,z0),P(bx.x+bw*(.42+c*.42),bx.y+bw,z0),
            P(bx.x+bw*(.42+c*.42),bx.y+bw,z1),P(bx.x+bw*(.16+c*.42),bx.y+bw,z1)],
            lit?'#ffffff':'rgba(33,36,46,0.28)');
    }
  }
  if(g>.88){
    const rp=eob((t-b.d-dur*.88)/.28);
    box(bx.x-.05,bx.y-.05,hc,bw+.1,bw+.1,7*rp,'#dedede',.2);
    if(b.big){
      const pz=hc+7*rp;box(bx.x+.36,bx.y+.36,pz,.12,.12,30*rp,'#21242e');
      const tp=P(bx.x+.42,bx.y+.42,pz+32*rp);
      ctx.fillStyle=Math.sin(t*6)>0?'#e60012':'#f68d1f';
      ctx.beginPath();ctx.arc(tp[0],tp[1],5*sc*rp,0,7);ctx.fill();
    }
  }
}

function drawCartridgePage(t){
  const s=t-3.8;if(s<=0)return;
  const big=BLD[4],zTop=big.h+32+112+Math.sin(t*1.8)*4;
  const e=P(2.55,3.5,zTop),pop=eob(s/.55);
  ctx.save();ctx.globalAlpha=clamp(s/.25);
  ctx.setTransform(dpr*TW/200,dpr*TH/200,0,dpr*sc,dpr*e[0],dpr*e[1]);
  ctx.translate(90,0);ctx.scale(pop,pop);ctx.translate(-90,0);
  ctx.fillStyle='#21242e';ctx.fillRect(5,6,184,120);
  ctx.fillStyle='#dedede';ctx.fillRect(0,0,184,120);
  ctx.strokeStyle='#3d4f97';ctx.lineWidth=3;ctx.strokeRect(0,0,184,120);
  ctx.fillStyle='#e60012';ctx.fillRect(0,0,184,14);
  for(let i=0;i<4;i++){
    const px=10+(i%2)*84,py=20+Math.floor(i/2)*48,pp=eob((s-.45-i*.35)/.35);if(pp<=0)continue;
    ctx.save();ctx.translate(px+38,py+20);ctx.scale(pp,pp);ctx.translate(-38,-20);
    ctx.fillStyle=PANEL[i];ctx.fillRect(0,0,76,42);ctx.strokeStyle='#21242e';ctx.lineWidth=2;ctx.strokeRect(0,0,76,42);
    if(i===0){ctx.fillStyle='#e60012';ctx.beginPath();ctx.arc(54,14,8,0,7);ctx.fill();ctx.fillStyle='#21242e';ctx.fillRect(10,28,36,8)}
    if(i===1){ctx.fillStyle='#fff';ctx.fillRect(10,10,56,22);ctx.fillStyle='#21242e';ctx.fillRect(16,17,44,4)}
    if(i===2){ctx.fillStyle='#21242e';ctx.beginPath();ctx.arc(26,22,10,0,7);ctx.arc(52,22,10,0,7);ctx.fill()}
    if(i===3){ctx.fillStyle='#e60012';ctx.font='bold 14px Silkscreen,sans-serif';ctx.fillText('BAM!',18,27)}
    ctx.restore();
  }
  ctx.restore();ctx.setTransform(dpr,0,0,dpr,0,0);
}

function frame(now){
  const t=(now-t0)/1000;mx+=(tmx-mx)*.07;my+=(tmy-my)*.07;
  ctx.setTransform(dpr,0,0,dpr,0,0);ctx.clearRect(0,0,W,H);
  drawCircuitBg(t);
  const bob=Math.sin(t*1.5)*5*sc*clamp((t-1.5)/1.5);
  camx=(mx-.5)*30*.8+Math.sin(t*.6)*5;camy=(my-.5)*10*.8+bob;
  const sa=clamp((t-.05)/.35);ctx.globalAlpha=sa;
  const ap=P(3.5,3.5,-155);
  poly([P(0,N,-62),P(N,N,-62),ap],'#3d4f97');poly([P(N,0,-62),P(N,N,-62),ap],'#21242e');
  box(0,0,-62,N,N,52,'#21242e',.15);ctx.globalAlpha=1;
  for(let x=0;x<N;x++)for(let y=0;y<N;y++){
    const dl=.1+Math.hypot(x-3,y-3)*.1,p=clamp((t-dl)/.6);if(p<=0)continue;
    const dz=(1-eob(p))*190,road=(y===2||y===4);
    ctx.globalAlpha=clamp(p*3);
    box(x,y,-10+dz,1,1,10,road?'#3d4f97':((x+y)%2?'#8ba1d4':'#9fbee7'),.25);
    if(road&&p>.95){poly([P(x+.15,y+.46,0),P(x+.85,y+.46,0),P(x+.85,y+.54,0),P(x+.15,y+.54,0)],'#ecab37')}
    ctx.globalAlpha=1;
  }
  const ta=clamp((t-5.2)/.6);if(ta>0){ctx.save();ctx.globalAlpha=ta;const k=TW/2/60;
    const o0=P(0,0);ctx.setTransform(dpr*k,dpr*k*TH/TW,-dpr*k,dpr*k*TH/TW,dpr*o0[0],dpr*o0[1]);
    ctx.font='700 32px Silkscreen,Arial Black,sans-serif';ctx.textAlign='center';ctx.fillStyle='#ecab37';
    ctx.fillText('PRESS START',3.5*60,6.72*60);ctx.restore();ctx.setTransform(dpr,0,0,dpr,0,0)}
  const items=BLD.map(b=>[b.x+b.y+1,()=>drawBuilding(b,t)]);
  items.sort((a,b)=>a[0]-b[0]).forEach(i=>i[1]());
  const sa2=clamp((t-4.3)/.6);if(sa2>0){const C=P(3.5,3.5,BLD[4].h+10);
    BLD.slice(0,4).forEach((b,i)=>{const A=P(b.x+.5,b.y+.5,b.h+10);ctx.save();ctx.globalAlpha=sa2;
      ctx.strokeStyle='#ecab37';ctx.lineWidth=2.5*sc;ctx.setLineDash([6*sc,6*sc]);ctx.lineDashOffset=-t*36;
      ctx.beginPath();ctx.moveTo(A[0],A[1]);ctx.lineTo(C[0],C[1]);ctx.stroke();ctx.setLineDash([]);
      const f=(t*.45+i*.25)%1,px=A[0]+(C[0]-A[0])*f,py=A[1]+(C[1]-A[1])*f-Math.sin(f*Math.PI)*12*sc;
      ctx.fillStyle='#e60012';ctx.fillRect(px-4*sc,py-4*sc,8*sc,8*sc);ctx.restore()})}
  drawCartridgePage(t);
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);

// Background Motion: Falling Shooting Stars + Progressive Pen-Drawing Strokes
const bfx=document.getElementById('bgfx'),bctx=bfx.getContext('2d'),heroEl=bfx.parentElement;
let BW=1,BH=1,bdpr=1;
function bresize(){const r=heroEl.getBoundingClientRect();bdpr=Math.min(2,devicePixelRatio||1);BW=r.width;BH=r.height;bfx.width=BW*bdpr;bfx.height=BH*bdpr}
addEventListener('resize',bresize);bresize();
const STARS=Array.from({length:12},(_,i)=>({x:(i*0.13)%1,y:(i*0.19)%0.7,sp:0.18+(i%4)*0.07,len:45+(i%3)*25,ph:i*1.3}));
const SKETCHES=[
  [[.04,.12],[.26,.08],[.28,.34],[.05,.38],[.04,.12]],
  [[.52,.10],[.88,.14],[.84,.48],[.50,.44]],
  [[.32,.66],[.48,.58],[.66,.74],[.46,.88],[.32,.66]]
];
function bframe(now){
  const t=now/1000;bctx.setTransform(bdpr,0,0,bdpr,0,0);bctx.clearRect(0,0,BW,BH);
  // 1) Falling shooting stars
  STARS.forEach(s=>{
    const p=(t*s.sp+s.ph)%1.4;if(p>1)return;
    const sx=(s.x*BW+p*220)%(BW+80)-40,sy=s.y*BH+p*170;
    const g=bctx.createLinearGradient(sx,sy,sx-s.len,sy-s.len*0.7);
    g.addColorStop(0,'rgba(255,243,176,0.95)');g.addColorStop(1,'rgba(255,243,176,0)');
    bctx.strokeStyle=g;bctx.lineWidth=2;bctx.beginPath();bctx.moveTo(sx,sy);bctx.lineTo(sx-s.len,sy-s.len*0.7);bctx.stroke();
    bctx.fillStyle='#ffffff';bctx.beginPath();bctx.arc(sx,sy,2.2,0,7);bctx.fill();
  });
  // 2) Progressive pen-drawing comic frame & flourish lines
  SKETCHES.forEach((pts,si)=>{
    const cyc=(t*0.28+si*0.33)%1.5,prog=Math.min(1,cyc),alpha=cyc>1?Math.max(0,1-(cyc-1)*2):0.55;
    if(alpha<=0.02)return;
    bctx.save();bctx.strokeStyle=`rgba(236,171,55,${alpha})`;bctx.lineWidth=1.8;bctx.setLineDash([6,4]);
    const segs=pts.length-1,total=prog*segs;
    bctx.beginPath();bctx.moveTo(pts[0][0]*BW,pts[0][1]*BH);
    for(let i=0;i<segs;i++){
      if(total<=i)break;
      const f=Math.min(1,total-i),x0=pts[i][0]*BW,y0=pts[i][1]*BH,x1=pts[i+1][0]*BW,y1=pts[i+1][1]*BH;
      bctx.lineTo(x0+(x1-x0)*f,y0+(y1-y0)*f);
    }
    bctx.stroke();bctx.restore();
  });
  requestAnimationFrame(bframe);
}
requestAnimationFrame(bframe);
})();
</script></body></html>"""


def render_hero(height: int = 590) -> None:
    html = HERO_HTML.replace("__HERO_BG__", _bg_data_uri(_HERO_BG))
    components.html(html, height=height)
