import random
import re

import streamlit as st

from avatar import interviewer
from llm import ask_ai
from prompts import feedback_prompt, question_prompt

st.set_page_config(page_title="AI Interview Coach", page_icon="🎤", layout="centered")

ROLES = {
    "💻 Software / IT": [
        "Python Developer", "Java Developer", "Web Developer (Frontend)",
        "Full Stack Developer (MERN)", "Data Analyst", "AI / ML Engineer",
        "Software Tester (QA)", "Cloud / DevOps Engineer", "Cyber Security Analyst",
    ],
    "⚙️ Core Engineering": [
        "Mechanical Engineer", "Electrical & Electronics Engineer", "Civil Engineer",
        "Electronics & Communication Engineer", "Production / Manufacturing Engineer",
        "Quality Control Engineer",
    ],
    "🧵 Textile & Garments": [
        "Garment Production Supervisor", "Merchandiser", "Quality Checker (Garments)",
        "Fashion / Pattern Designer", "Textile Machine Operator",
    ],
    "💼 Business & Management": [
        "HR Executive", "Sales / Marketing Executive", "Accountant",
        "Bank Clerk / PO", "Operations / Supply Chain Executive",
        "Customer Support Executive",
    ],
    "🎓 Teaching & Others": [
        "School Teacher", "College Lecturer", "Nurse / Healthcare Assistant",
        "Fresher - General HR Round",
    ],
}
CUSTOM = "✏️ Custom role (type your own)"
INTROS = ["Alright, here's my next question. ", "Okay. Let's move on. ",
          "Good. Next question. ", "Let's continue. "]

# ---------- Helpers ----------
def clean_caption(text):
    return re.sub(r"[*#`]", "", text).strip().strip('"')


def clean_for_speech(text):
    t = re.sub(r"Score:\s*(\d+(?:\.\d+)?)\s*/\s*10", r"You scored \1 out of 10.", text)
    t = re.sub(r"[*#`_>]+", "", t)
    t = re.sub(r"^\s*[-•]\s*", "", t, flags=re.M)
    t = re.sub(r"\s*\n+\s*", ". ", t)
    t = re.sub(r"([.:!?])\.", r"\1", t)
    return t.strip()


# ---------- Style ----------
st.markdown(
    """
    <style>
    #MainMenu, footer {visibility: hidden;}
    .block-container {padding-top: 1.6rem; max-width: 760px;}
    .hero {text-align: center; margin-bottom: 0.8rem;}
    .hero h1 {font-size: 2.1rem; margin: 0 0 0.1rem 0;
        background: linear-gradient(90deg, #6366f1, #ec4899);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;}
    .hero p {opacity: 0.7; margin: 0;}
    .stButton > button {width: 100%; border-radius: 12px; font-weight: 600; padding: 0.6rem 1rem;}
    </style>
    <div class="hero"><h1>🎤 AI Interview Coach</h1>
    <p>Face a virtual interviewer. Get instant feedback.</p></div>
    """,
    unsafe_allow_html=True,
)

# ---------- State ----------
defaults = {
    "question": "", "feedback": "", "score": None, "answer": "",
    "asked": [], "scores": [], "history": [], "say": None,
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------- Sidebar ----------
with st.sidebar:
    st.header("⚙️ Interview setup")
    who = st.radio("Interviewer", ["Priya 👩‍💼", "Arjun 👨‍💼"], horizontal=True)
    name, gender = ("Priya", "female") if who.startswith("Priya") else ("Arjun", "male")

    field = st.selectbox("Field", list(ROLES) + [CUSTOM])
    if field == CUSTOM:
        role = st.text_input("Your role", placeholder="e.g. Electrician, Pharmacist").strip() or "Fresher"
    else:
        role = st.selectbox("Job role", ROLES[field])

    round_type = st.radio("Round", ["Technical", "HR / Behavioural"], horizontal=True)
    level = st.radio("Difficulty", ["Beginner", "Intermediate", "Advanced"], horizontal=True)
    voice_on = st.toggle("🔊 Interviewer voice", value=True)

    st.divider()
    st.subheader("📊 Progress")
    prog_slot = st.empty()
    if st.session_state.scores and st.button("Reset progress"):
        st.session_state.scores = []
        st.session_state.history = []

role_str = f"{role} ({level} level, {round_type} round)"

# ---------- Interviewer (filled at the end of the script) ----------
avatar_slot = st.empty()

# ---------- New question ----------
label = "🎯 Start interview" if not st.session_state.question else "➡️ Next question"
if st.button(label, type="primary"):
    first = not st.session_state.asked
    with st.spinner(f"{name} is preparing a question..."):
        try:
            try:
                prompt = question_prompt(role_str, st.session_state.asked)
            except TypeError:
                prompt = question_prompt(role_str)
            q = clean_caption(ask_ai(prompt))
            st.session_state.question = q
            st.session_state.asked.append(q)
            st.session_state.feedback = ""
            st.session_state.score = None
            st.session_state.answer = ""
            intro = (f"Hello, I'm {name}. Welcome to your interview. Let's begin. "
                     if first else random.choice(INTROS))
            st.session_state.say = {"speech": intro + q, "caption": q, "auto": voice_on}
        except Exception as e:
            st.error(f"Error: {e}")

# ---------- Answer ----------
if st.session_state.question:
    st.text_area("✍️ Your answer", key="answer", height=150,
                 placeholder="Answer like you would in a real interview...")

    if st.button("📝 Get feedback"):
        answer = st.session_state.answer
        if answer.strip() == "":
            st.warning("Please type your answer first.")
        else:
            with st.spinner(f"{name} is reviewing your answer..."):
                try:
                    f = ask_ai(feedback_prompt(role_str, st.session_state.question, answer))
                    st.session_state.feedback = f
                    m = re.search(r"Score:\s*(\d+(?:\.\d+)?)\s*/\s*10", f)
                    score = float(m.group(1)) if m else None
                    st.session_state.score = score
                    if score is not None:
                        st.session_state.scores.append(score)
                    st.session_state.history.append(
                        {"role": role, "q": st.session_state.question, "a": answer, "score": score})
                    st.session_state.say = {
                        "speech": "Thank you for your answer. " + clean_for_speech(f),
                        "caption": "Thanks for your answer! My feedback is below 👇",
                        "auto": voice_on,
                    }
                except Exception as e:
                    st.error(f"Error: {e}")

# ---------- Feedback card ----------
if st.session_state.feedback:
    with st.container(border=True):
        st.markdown("#### 🎓 Coach feedback")
        score = st.session_state.score
        if score is not None:
            st.metric("Score", f"{score:g} / 10")
            st.progress(min(max(score / 10, 0.0), 1.0))
        body = re.sub(r"Score:\s*[\d.]+\s*/\s*10\s*", "", st.session_state.feedback, count=1)
        st.markdown(body)

if st.session_state.history:
    with st.expander("📜 Past answers"):
        for h in reversed(st.session_state.history[-10:]):
            sc = f"{h['score']:g}/10" if h["score"] is not None else "-"
            st.markdown(f"**{h['role']}** · Score: **{sc}**  \n**Q:** {h['q']}  \n**Your answer:** {h['a']}")
            st.divider()

# ---------- Fill the interviewer + progress at the end ----------
if not st.session_state.question:
    st.session_state.say = {
        "speech": f"Hi, I'm {name}, your interviewer today. Pick your role on the left, then press Start interview.",
        "caption": f"Hi, I'm {name}, your interviewer today. Pick your role on the left, then press Start interview.",
        "auto": False,
    }

say = st.session_state.say
with avatar_slot.container():
    interviewer(
        say["speech"], say["caption"], gender=gender, name=name,
        autoplay=bool(say["auto"] and voice_on),
        status="Your turn to answer" if st.session_state.question else "Ready when you are",
    )
st.session_state.say["auto"] = False

with prog_slot.container():
    scores = st.session_state.scores
    c1, c2 = st.columns(2)
    c1.metric("Answers", len(scores))
    c2.metric("Avg score", f"{sum(scores) / len(scores):.1f}" if scores else "-")
    if len(scores) > 1:
        st.line_chart(scores, height=110)
