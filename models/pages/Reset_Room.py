import streamlit as st
import streamlit.components.v1 as components

from utils.ui import footer, load_css, render_app_sidebar


st.set_page_config(page_title="One-minute reset · MediMind", page_icon="🌿", layout="wide")
load_css()
render_app_sidebar()

st.markdown("<div class='mm-eyebrow'>A QUIET MOMENT · JUST FOR YOU</div>", unsafe_allow_html=True)
st.title("The one-minute reset.")
st.caption("A small, optional pause in the middle of your day. Follow the gentle rhythm, or simply sit quietly. Stop at any time and return to your usual breathing if the exercise feels uncomfortable.")

with st.container(border=True):
    st.markdown("#### Find a comfortable position")
    st.write("Let your shoulders soften. There is nothing to achieve here. When you are ready, start the one-minute rhythm below.")

reset_room = r"""
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
*{box-sizing:border-box}body{margin:0;background:#f8f9f5;color:#19312d;font-family:Segoe UI,system-ui,sans-serif}
.shell{min-height:340px;border:1px solid #e5ece7;border-radius:22px;background:linear-gradient(135deg,#f0f5ec,#fffdf8);padding:28px;display:grid;grid-template-columns:minmax(180px,.8fr) 1fr;align-items:center;gap:26px}
.visual{height:235px;display:grid;place-items:center}.orb{width:148px;height:148px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff 0,#d6e9d8 48%,#9fc8b4 100%);box-shadow:0 16px 40px #176d5820;transform:scale(.86);transition:transform 4s ease-in-out,box-shadow 4s ease-in-out;display:grid;place-items:center;color:#285c4c;font-size:13px;font-weight:700;letter-spacing:.04em}.orb.inhale{transform:scale(1.14);box-shadow:0 18px 58px #176d5830}.orb.exhale{transform:scale(.86)}
.kicker{font-size:11px;letter-spacing:.17em;font-weight:800;color:#176d58}.phase{font-size:clamp(24px,4vw,34px);line-height:1.1;letter-spacing:-.04em;margin:8px 0}.hint{color:#71807a;line-height:1.65;margin:0}.timer{font-variant-numeric:tabular-nums;font-size:26px;font-weight:750;margin:18px 0;color:#19312d}.controls{display:flex;gap:10px;flex-wrap:wrap}.controls button{font:inherit;font-weight:650;border-radius:11px;padding:11px 17px;cursor:pointer;border:1px solid #dce6df;background:#fffdf8;color:#19312d}.controls button.primary{background:#176d58;color:white;border-color:#176d58}.controls button:focus-visible{outline:3px solid #8fbea7;outline-offset:2px}.privacy{font-size:12px;color:#7b8983;margin-top:14px}
@media(max-width:580px){.shell{grid-template-columns:1fr;gap:0;padding:18px}.visual{height:170px}.orb{width:125px;height:125px}}
@media(prefers-reduced-motion:reduce){.orb{transition:none}}
</style>
</head>
<body>
<main class="shell" aria-label="One-minute paced breathing exercise">
 <div class="visual"><div class="orb" id="orb" aria-hidden="true">✳</div></div>
 <section>
  <div class="kicker">ONE MINUTE · OPTIONAL</div>
  <h2 class="phase" id="phase" aria-live="polite">Ready when you are</h2>
  <p class="hint" id="hint">Breathe in gently as the circle grows, then breathe out as it softens. No breath holds.</p>
  <div class="timer" id="timer" aria-label="Time remaining">01:00</div>
  <div class="controls"><button class="primary" id="start" type="button">Begin</button><button id="reset" type="button">Reset</button></div>
  <p class="privacy">Runs in this page only. No audio, camera, notifications or health data are used.</p>
 </section>
</main>
<script>
(()=>{
 const phase=document.getElementById('phase'),hint=document.getElementById('hint'),timer=document.getElementById('timer'),orb=document.getElementById('orb'),start=document.getElementById('start'),reset=document.getElementById('reset');
 let remaining=60,elapsed=0,handle=null,running=false;
 function render(){const mm=String(Math.floor(remaining/60)).padStart(2,'0'),ss=String(remaining%60).padStart(2,'0');timer.textContent=`${mm}:${ss}`;timer.setAttribute('aria-label',`${remaining} seconds remaining`)}
 function rhythm(){if(remaining===0){phase.textContent='A moment, just for you.';hint.textContent='Your minute is complete. Take your time before returning to your day.';orb.className='orb';start.textContent='Begin again';running=false;clearInterval(handle);handle=null;remaining=60;elapsed=0;return}const inhale=elapsed%10<4;phase.textContent=inhale?'Breathe in gently':'Breathe out slowly';hint.textContent=inhale?'Let the circle grow at a comfortable pace.':'Let the circle soften. Keep the exhale easy.';orb.className=`orb ${inhale?'inhale':'exhale'}`}
 start.addEventListener('click',()=>{if(running){clearInterval(handle);handle=null;running=false;start.textContent='Resume';orb.className='orb';phase.textContent='Paused';hint.textContent='Take your time. Resume when you feel ready.';return}running=true;start.textContent='Pause';rhythm();handle=setInterval(()=>{remaining-=1;elapsed+=1;render();rhythm()},1000)});
 reset.addEventListener('click',()=>{clearInterval(handle);handle=null;running=false;remaining=60;elapsed=0;render();orb.className='orb';phase.textContent='Ready when you are';hint.textContent='Breathe in gently as the circle grows, then breathe out as it softens. No breath holds.';start.textContent='Begin'});
 render();
})();
</script>
</body>
</html>
"""
components.html(reset_room, height=375, scrolling=False)

with st.expander("A note about this exercise"):
    st.write("This optional breathing pause is a general wellbeing feature, not treatment or medical advice. Breathe normally if you prefer. Stop if you feel uncomfortable, dizzy or short of breath, and seek professional advice if you have questions about whether breathing exercises are suitable for you.")

footer()
