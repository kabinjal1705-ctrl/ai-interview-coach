import html as _html
import json

import streamlit as st
import streamlit.components.v1 as components

SKIN = "#e2b08a"
SKIN_SHADE = "#cf9a73"


def _svg(gender):
    f = gender == "female"
    hair = "#1c1210"
    blazer = "#4f46e5" if f else "#1e293b"
    lapel = "#4338ca" if f else "#0f172a"
    lip = "#c0395a" if f else "#a53a3a"

    back = (
        f'<path d="M80 125 C60 35 240 35 220 125 L240 270 C205 292 95 292 60 270 Z" fill="{hair}"/>'
        if f else ""
    )
    front = (
        f'<path d="M86 128 C80 52 122 36 152 36 C196 36 222 62 214 128 C206 96 188 80 162 74 C142 94 112 104 86 128 Z" fill="{hair}"/>'
        if f else
        f'<path d="M87 122 C80 50 112 34 152 34 C194 34 222 52 213 122 C208 96 192 82 168 78 C140 90 108 86 87 122 Z" fill="{hair}"/>'
    )
    accessory = (
        '<path d="M126 256 Q150 284 174 256" stroke="#fbbf24" stroke-width="2.5" fill="none"/>'
        '<circle cx="150" cy="277" r="3.5" fill="#fbbf24"/>'
        '<circle cx="89" cy="160" r="3.5" fill="#fbbf24"/><circle cx="211" cy="160" r="3.5" fill="#fbbf24"/>'
        if f else
        '<path d="M143 255 L157 255 L160 266 L140 266 Z" fill="#6366f1"/>'
        '<path d="M141 266 L159 266 L164 322 L150 336 L136 322 Z" fill="#6366f1"/>'
    )
    lashes = (
        f'<path d="M111 131 Q106 129 104 124" stroke="{hair}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
        f'<path d="M189 131 Q194 129 196 124" stroke="{hair}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
        if f else ""
    )

    return f"""
<svg id="av" viewBox="0 0 300 340" xmlns="http://www.w3.org/2000/svg">
  {back}
  <rect x="131" y="190" width="38" height="70" rx="16" fill="{SKIN_SHADE}"/>
  <path d="M18 340 C18 272 70 246 150 246 C230 246 282 272 282 340 Z" fill="{blazer}"/>
  <path d="M121 247 L150 298 L179 247 Z" fill="#ffffff"/>
  <path d="M121 247 L150 298 L124 340 L88 340 L98 268 Z" fill="{lapel}"/>
  <path d="M179 247 L150 298 L176 340 L212 340 L202 268 Z" fill="{lapel}"/>
  {accessory}
  <g class="head">
    <ellipse cx="88" cy="142" rx="9" ry="15" fill="{SKIN}"/>
    <ellipse cx="212" cy="142" rx="9" ry="15" fill="{SKIN}"/>
    <ellipse cx="150" cy="135" rx="62" ry="72" fill="{SKIN}"/>
    {front}
    <path d="M106 119 Q122 109 138 117" stroke="{hair}" stroke-width="4.5" fill="none" stroke-linecap="round"/>
    <path d="M162 117 Q178 109 194 119" stroke="{hair}" stroke-width="4.5" fill="none" stroke-linecap="round"/>
    <g class="eye"><ellipse cx="122" cy="136" rx="11" ry="8" fill="#fff"/><circle cx="122" cy="137" r="5.5" fill="#3b2314"/><circle cx="124" cy="135" r="1.8" fill="#fff"/></g>
    <g class="eye"><ellipse cx="178" cy="136" rx="11" ry="8" fill="#fff"/><circle cx="178" cy="137" r="5.5" fill="#3b2314"/><circle cx="180" cy="135" r="1.8" fill="#fff"/></g>
    {lashes}
    <path d="M150 140 Q144 160 151 165 Q156 166 158 163" stroke="#b9805a" stroke-width="2.5" fill="none" stroke-linecap="round"/>
    <circle cx="104" cy="164" r="10" fill="#f19a8a" opacity="0.35"/>
    <circle cx="196" cy="164" r="10" fill="#f19a8a" opacity="0.35"/>
    <path id="smile" d="M127 178 Q150 198 173 178" stroke="{lip}" stroke-width="4.5" fill="none" stroke-linecap="round"/>
    <g id="talk"><ellipse cx="150" cy="184" rx="16" ry="10" fill="#6b1d2a"/><ellipse cx="150" cy="190" rx="8" ry="4" fill="#e0707f"/></g>
  </g>
</svg>"""


TEMPLATE = r"""
<!DOCTYPE html><html><head><meta charset="utf-8">
<style>
*{box-sizing:border-box}
body{margin:0;font-family:Inter,system-ui,"Segoe UI",Roboto,sans-serif;background:transparent}
.card{position:relative;overflow:hidden;color:#fff;border-radius:22px;padding:14px 18px 16px;
  background:radial-gradient(circle at 50% 0%,#4c1d95 0%,#1e1b4b 55%,#0f172a 100%);
  box-shadow:0 10px 30px rgba(15,23,42,.35)}
.badge{display:inline-flex;align-items:center;gap:6px;font-size:11px;letter-spacing:.12em;font-weight:700;
  background:rgba(255,255,255,.12);padding:4px 10px;border-radius:999px}
.dot{width:8px;height:8px;border-radius:50%;background:#f43f5e;animation:rec 1.4s infinite}
.glow{position:absolute;left:50%;top:60px;width:240px;height:240px;margin-left:-120px;border-radius:50%;
  background:radial-gradient(circle,rgba(236,72,153,.5),transparent 65%);opacity:.22;transition:opacity .3s}
.talking .glow{opacity:1;animation:pulse 1.3s ease-in-out infinite}
.stage{position:relative;display:flex;justify-content:center;margin-top:4px}
#av{height:210px;width:auto;transform-origin:50% 100%;animation:breathe 4s ease-in-out infinite;
  filter:drop-shadow(0 8px 14px rgba(0,0,0,.35))}
.head{transform-box:view-box;transform-origin:150px 250px}
.talking .head{animation:sway 2.6s ease-in-out infinite}
.eye{transform-box:fill-box;transform-origin:center;animation:blink 4.6s infinite}
#talk{display:none;transform-box:fill-box;transform-origin:center top;transition:transform .09s}
.talking #smile{display:none}
.talking #talk{display:block}
.who{text-align:center;margin-top:2px;font-size:15px}
.who span{opacity:.7}
.status{display:flex;justify-content:center;align-items:center;gap:8px;font-size:12.5px;opacity:.85;margin-top:2px;min-height:18px}
.eq{display:inline-flex;align-items:flex-end;gap:2px;height:12px}
.eq i{display:block;width:3px;height:3px;background:#f9a8d4;border-radius:2px}
.talking .eq i{animation:eq .7s ease-in-out infinite}
.eq i:nth-child(2){animation-delay:.12s!important}.eq i:nth-child(3){animation-delay:.24s!important}.eq i:nth-child(4){animation-delay:.36s!important}
.bubble{position:relative;background:rgba(255,255,255,.11);border:1px solid rgba(255,255,255,.2);border-radius:16px;
  padding:12px 14px;margin-top:10px;font-size:15.5px;line-height:1.5;max-height:118px;overflow:auto}
.controls{display:flex;gap:8px;justify-content:center;margin-top:10px}
button{cursor:pointer;border:0;border-radius:999px;padding:8px 16px;font-size:13px;font-weight:600;color:#fff;
  background:rgba(255,255,255,.16)}
button:hover{background:rgba(255,255,255,.26)}
button.main{background:linear-gradient(90deg,#6366f1,#ec4899)}
@keyframes blink{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.08)}}
@keyframes breathe{0%,100%{transform:scale(1)}50%{transform:scale(1.012)}}
@keyframes sway{0%,100%{transform:rotate(-1.4deg)}50%{transform:rotate(1.4deg)}}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.08)}}
@keyframes rec{0%,100%{opacity:1}50%{opacity:.3}}
@keyframes eq{0%,100%{height:3px}50%{height:12px}}
</style></head>
<body>
<div class="card" id="card">
  <div class="glow"></div>
  <span class="badge"><span class="dot"></span> LIVE INTERVIEW</span>
  <div class="stage">__SVG__</div>
  <div class="who"><b>__NAME__</b> <span>· Interviewer</span></div>
  <div class="status"><span class="eq"><i></i><i></i><i></i><i></i></span><span id="status">__STATUS__</span></div>
  <div class="bubble">__CAPTION__</div>
  <div class="controls">
    <button class="main" id="play">&#128266; Play voice</button>
    <button id="stop">&#9632; Stop</button>
  </div>
</div>
<script>
const SPEECH = __SPEECH__;
const AUTOPLAY = __AUTOPLAY__;
const GENDER = __GENDER__;
const IDLE = __STATUS_JSON__;
const synth = window.speechSynthesis;
const card = document.getElementById('card');
const statusEl = document.getElementById('status');
const talk = document.getElementById('talk');
let voice = null, mouthTimer = null;

const HINTS = {
  female: ['aria','jenny','neerja','zira','heera','swara','samantha','karen','moira','veena','female','susan','hazel','libby','sonia','emma'],
  male: ['guy','ryan','prabhat','ravi','david','mark','daniel','alex','rishi','male','george','thomas','brian']
};
function has(name, list){
  return list.some(h => new RegExp('(^|[^a-z])' + h + '([^a-z]|$)').test(name));
}
function pickVoice(){
  if(!synth){ return; }
  const vs = synth.getVoices().filter(v => /^en/i.test(v.lang));
  if(!vs.length){ voice = null; return; }
  const mine = HINTS[GENDER], other = HINTS[GENDER === 'female' ? 'male' : 'female'];
  let best = null, bs = -1e9;
  vs.forEach(v => {
    const n = v.name.toLowerCase(); let s = 0;
    if(/en[-_]in/i.test(v.lang)) s += 30; else if(/en[-_]gb/i.test(v.lang)) s += 18; else if(/en[-_]us/i.test(v.lang)) s += 14;
    if(n.includes('natural')) s += 45;
    if(n.includes('online')) s += 15;
    if(n.includes('google')) s += 10;
    if(has(n, mine)) s += 28;
    if(has(n, other)) s -= 50;
    if(!v.localService) s += 5;
    if(s > bs){ bs = s; best = v; }
  });
  voice = best;
}
function setSpeaking(on){
  card.classList.toggle('talking', on);
  statusEl.textContent = on ? 'Speaking...' : IDLE;
  clearInterval(mouthTimer);
  if(on){
    mouthTimer = setInterval(() => {
      talk.style.transform = 'scale(' + (0.85 + Math.random()*0.3) + ',' + (0.2 + Math.random()*0.85) + ')';
    }, 110);
  }
}
function sentences(t){
  return (t.replace(/\s+/g,' ').trim().match(/[^.!?]+[.!?]*/g) || []).map(s => s.trim()).filter(Boolean);
}
function speak(){
  if(!synth){ statusEl.textContent = 'Voice not supported in this browser'; return; }
  synth.cancel();
  pickVoice();
  const parts = sentences(SPEECH);
  if(!parts.length){ return; }
  setTimeout(() => {
    parts.forEach((p, i) => {
      const u = new SpeechSynthesisUtterance(p);
      if(voice){ u.voice = voice; u.lang = voice.lang; } else { u.lang = 'en-IN'; }
      u.rate = 0.95;
      u.pitch = GENDER === 'female' ? 1.05 : 0.92;
      if(i === 0){ u.onstart = () => setSpeaking(true); }
      if(i === parts.length - 1){ u.onend = () => setSpeaking(false); }
      u.onerror = (e) => {
        setSpeaking(false);
        if(e.error === 'not-allowed'){ statusEl.textContent = 'Tap "Play voice" to hear me'; }
      };
      synth.speak(u);
    });
  }, 80);
}
document.getElementById('play').onclick = speak;
document.getElementById('stop').onclick = () => { if(synth){ synth.cancel(); } setSpeaking(false); };
window.addEventListener('pagehide', () => { if(synth){ synth.cancel(); } });

if(synth){
  synth.onvoiceschanged = pickVoice;
  if(AUTOPLAY && SPEECH){
    if(synth.getVoices().length){ speak(); }
    else { setTimeout(speak, 700); }
  }
}
</script></body></html>
"""


def _js(value):
    return json.dumps(value).replace("</", "<\\/")


def interviewer(speech, caption, gender="female", name="Priya",
                autoplay=False, status="Ready when you are", height=500):
    page = (
        TEMPLATE
        .replace("__SVG__", _svg(gender))
        .replace("__NAME__", _html.escape(name))
        .replace("__CAPTION__", _html.escape(caption))
        .replace("__STATUS_JSON__", _js(status))
        .replace("__STATUS__", _html.escape(status))
        .replace("__SPEECH__", _js(speech))
        .replace("__AUTOPLAY__", "true" if autoplay else "false")
        .replace("__GENDER__", _js(gender))
    )
    page = page.strip()
    if hasattr(st, "iframe"):  # newer Streamlit
        st.iframe(page, height=height)
    else:  # older Streamlit
        components.html(page, height=height)
