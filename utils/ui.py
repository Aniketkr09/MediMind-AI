"""Shared editorial-style design system for all MediMind screens."""

import streamlit as st
from html import escape


def render_app_sidebar():
    """Render one consistent navigation menu on the home page and every screen."""
    from utils.session import is_logged_in, logout_session

    with st.sidebar:
        st.markdown("<div class='mm-eyebrow'>YOUR PRIVATE WELLNESS STUDIO</div>", unsafe_allow_html=True)
        st.markdown("## ✳️ MediMind")
        st.caption("Health clarity, at your pace.")
        st.divider()
        st.page_link("App.py", label="Home", icon="🏠")
        st.page_link("pages/Reset_Room.py", label="One-minute reset", icon="🌿")
        if is_logged_in():
            st.write(f"Good to see you, {st.session_state.get('user_name', 'friend')}")
            st.markdown("**YOUR WORKSPACE**")
            for path, label, icon in [
                ("pages/Symptom_Analyzer.py", "Symptom journal", "🩺"),
                ("pages/Medicine_Guide.py", "Medicine library", "💊"),
                ("pages/Care_Planner.py", "Care planner", "🗓️"),
                ("pages/AI_Chatbot.py", "Health companion", "✳️"),
                ("pages/Profile.py", "Health profile", "👤"),
                ("pages/Analytics.py", "Your trends", "📈"),
                ("pages/Health_Report.py", "Appointment brief", "📋"),
                ("pages/Diet_Exercise.py", "Food & movement", "🥗"),
                ("pages/Disease_Prediction.py", "Explore the sample model", "🧬"),
                ("pages/Voice_Assistant.py", "Ask in your own words", "🎙️"),
            ]:
                st.page_link(path, label=label, icon=icon)
            st.divider()
            if st.button("Sign out", width="stretch"):
                logout_session()
                st.rerun()
        else:
            st.caption("Sign in to save your health notes and daily check-ins.")
            st.page_link("pages/Login.py", label="Sign in", icon="🔐", width="stretch")
            st.page_link("pages/Register.py", label="Create your account", icon="✳️", width="stretch")
        st.divider()
        st.caption("A considered companion to real-world care.")


def load_css():
    st.markdown("""
    <style>
    :root{--mm-ink:#19312d;--mm-muted:#778782;--mm-green:#176d58;--mm-mint:#eaf3ed;--mm-line:#e5ece7;--mm-white:#fffdf8;--mm-bg:#f8f9f5}
    html,body,[class*="css"]{font-family:'Segoe UI',system-ui,-apple-system,sans-serif;color:var(--mm-ink)}
    .stApp{background:var(--mm-bg)}
    h1,h2,h3{font-family:'Segoe UI',system-ui,sans-serif;letter-spacing:-.045em;color:var(--mm-ink)}
    h1{font-weight:800;letter-spacing:-.06em}
    section[data-testid="stSidebar"]{background:#f0f4ed;border-right:1px solid var(--mm-line)}
    section[data-testid="stSidebar"] .stMarkdown h2{font-family:'Segoe UI',system-ui,sans-serif;letter-spacing:-.05em}
    .stApp [data-testid="stMetric"]{background:var(--mm-white);padding:1rem 1.1rem;border:1px solid var(--mm-line);border-radius:16px}
    .stApp [data-testid="stMetricLabel"] p{font-size:.84rem;color:var(--mm-muted);font-weight:600}
    .stApp [data-testid="stMetricValue"]{font-family:'Segoe UI',system-ui,sans-serif;letter-spacing:-.055em}
    div[data-testid="stVerticalBlockBorderWrapper"]{border-color:var(--mm-line);border-radius:18px;background:var(--mm-white)}
    .stButton>button,.stFormSubmitButton>button{border-radius:12px;border-color:var(--mm-line);font-weight:650;min-height:2.65rem;transition:all .16s ease}
    .stButton>button[kind="primary"],.stFormSubmitButton>button[kind="primary"]{background:var(--mm-green);border-color:var(--mm-green)}
    .stButton>button:hover,.stFormSubmitButton>button:hover{border-color:#176d58;color:#176d58;transform:translateY(-1px)}
    .stTextInput input,.stNumberInput input,.stSelectbox>div>div,.stTextArea textarea{border-radius:11px!important}
    div[data-testid="stAlert"]{border-radius:13px}
    hr{border-color:var(--mm-line)}
    .mm-kicker{font-size:.73rem;font-weight:800;letter-spacing:.15em;text-transform:uppercase;color:var(--mm-green);margin:0 0 .65rem}
    .mm-banner{background:linear-gradient(120deg,#e8f1e8 0%,#f2f3e8 58%,#f8eee1 100%);border:1px solid #e4ebe0;border-radius:26px;padding:2rem 2.15rem;margin:.25rem 0 1.35rem;position:relative;overflow:hidden}
    .mm-banner:after{content:'✳';position:absolute;right:5%;top:-42px;font-size:190px;line-height:1;color:rgba(23,109,88,.055)}
    .mm-banner h1{font-size:clamp(2rem,4vw,3.05rem);margin:0 0 .5rem;max-width:720px}
    .mm-banner p{color:#64746e;font-size:1rem;max-width:590px;margin:0;line-height:1.7}
    .mm-eyebrow{font-size:.74rem;letter-spacing:.14em;text-transform:uppercase;font-weight:800;color:var(--mm-green);margin-bottom:.8rem}
    .mm-chip{display:inline-block;padding:.3rem .65rem;background:#edf3e9;color:#355f50;border-radius:999px;font-size:.76rem;font-weight:700}
    .mm-footer{color:#84918b;font-size:.78rem;padding:1rem 0 0;line-height:1.8}
    @media(max-width:720px){.mm-banner{padding:1.45rem;border-radius:20px}.mm-banner h1{font-size:2rem}}
    </style>
    """, unsafe_allow_html=True)


def hero(title, subtitle):
    safe_title = escape(str(title)).replace("\n", "<br>")
    safe_subtitle = escape(str(subtitle)).replace("\n", "<br>")
    st.markdown(f'<div class="mm-banner"><div class="mm-eyebrow">Your personal wellness studio</div><h1>{safe_title}</h1><p>{safe_subtitle}</p></div>', unsafe_allow_html=True)


def header(title, description):
    hero(title, description)


def card(title, text, icon="✳"):
    with st.container(border=True):
        st.markdown(f"### {icon} &nbsp; {title}")
        st.write(text)


def feature_card(title, text, icon="✳"):
    card(title, text, icon)


def metric_card(title, value, icon="✳"):
    st.metric(label=f"{icon}  {title}", value=value)


def health_status(title, value, description, status="good"):
    with st.container(border=True):
        st.markdown(f"### {title}")
        st.metric("Status", value)
        if status == "good":
            st.success(description)
        elif status == "warning":
            st.warning(description)
        else:
            st.error(description)


def chat_message(message, role="ai"):
    st.chat_message("user" if role == "user" else "assistant").write(message)


def section(title, description=None):
    st.subheader(title)
    if description:
        st.caption(description)


def footer():
    st.markdown('<div class="mm-footer">MEDIMIND AI &nbsp;·&nbsp; A thoughtful space for everyday health literacy.<br>For education and wellness tracking only. This service cannot diagnose, treat or replace medical advice. If you may be experiencing an emergency, contact local emergency services.</div>', unsafe_allow_html=True)
