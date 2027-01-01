
import streamlit as st

from utils.ui import footer
from utils.auth import login_user
from utils.session import login_session


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="MediMind AI | Login",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="collapsed"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown(
    """
    <style>
    .login-wrapper {
        max-width: 650px;
        margin: auto;
        padding: 20px;
    }

    .brand {
        text-align: center;
        margin-bottom: 25px;
    }

    .brand-icon {
        width: 78px;
        height: 78px;
        margin: auto;
        border-radius: 24px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 42px;
        background: linear-gradient(135deg, #00bfa6, #2196f3);
        box-shadow: 0 12px 35px rgba(0, 150, 136, 0.25);
    }

    .brand-title {
        font-size: 36px;
        font-weight: 800;
        margin-top: 16px;
    }

    .brand-subtitle {
        font-size: 15px;
        opacity: 0.65;
        max-width: 520px;
        margin: 8px auto;
        line-height: 1.6;
    }

    .login-card {
        padding: 28px;
        border-radius: 24px;
        border: 1px solid rgba(128, 128, 128, 0.18);
        background: rgba(128, 128, 128, 0.04);
        box-shadow: 0 15px 45px rgba(0, 0, 0, 0.08);
    }

    .security {
        text-align: center;
        font-size: 12px;
        opacity: 0.6;
        margin-top: 16px;
    }

    .feature-box {
        padding: 20px;
        border-radius: 18px;
        border: 1px solid rgba(128, 128, 128, 0.15);
        background: rgba(128, 128, 128, 0.035);
        min-height: 145px;
    }

    .feature-icon {
        font-size: 28px;
        margin-bottom: 8px;
    }

    .feature-title {
        font-weight: 700;
        font-size: 16px;
        margin-bottom: 5px;
    }

    .feature-text {
        font-size: 13px;
        opacity: 0.65;
        line-height: 1.5;
    }

    .trust {
        text-align: center;
        padding: 18px;
        border-radius: 18px;
        background: rgba(0, 150, 136, 0.06);
        border: 1px solid rgba(0, 150, 136, 0.12);
        margin: 25px 0;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# BRAND SECTION
# --------------------------------------------------

st.markdown(
    """
    <div class="login-wrapper">
        <div class="brand">
            <div class="brand-icon">🧠</div>
            <div class="brand-title">MediMind AI</div>
            <div class="brand-subtitle">
                Your intelligent healthcare information companion.
                Explore health insights, medicine knowledge and
                AI-powered wellness tools in one platform.
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# LOGIN FORM
# --------------------------------------------------

st.markdown(
    """
    <div style="text-align:center;">
        <h2>Welcome Back 👋</h2>
        <p style="opacity:0.65;">
            Sign in to continue to your healthcare dashboard
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

with st.form("medimind_login_form", clear_on_submit=False):

    email = st.text_input(
        "📧 Email Address",
        placeholder="Enter your email address"
    )

    password = st.text_input(
        "🔐 Password",
        type="password",
        placeholder="Enter your password"
    )

    remember = st.checkbox(
        "Remember this session"
    )

    login_button = st.form_submit_button(
        "🚀 Sign In to MediMind AI",
        use_container_width=True
    )


# --------------------------------------------------
# LOGIN AUTHENTICATION
# --------------------------------------------------

if login_button:

    if not email.strip() or not password:

        st.warning(
            "Please enter both email address and password."
        )

    else:

        try:

            user = login_user(
                email.strip(),
                password
            )

            if user:

                login_session(
                    user[0],
                    user[1]
                )

                st.success(
                    f"Welcome back, {user[1]}! 🎉"
                )

                st.page_link(
                    "App.py",
                    label="🏠 Continue to Dashboard",
                    use_container_width=True
                )

            else:

                st.error(
                    "Invalid email or password. "
                    "Please check your credentials and try again."
                )

        except Exception as e:

            st.error(
                "Unable to log in. Please try again."
            )

            st.exception(e)


# --------------------------------------------------
# PRIVACY AND SAFETY
# --------------------------------------------------

st.markdown(
    """
    <div class="trust">
        🛡️ <strong>Privacy & Safety</strong><br>
        <span style="font-size:13px;opacity:0.7;">
        MediMind AI is designed for educational healthcare information
        and does not replace professional medical advice.
        </span>
    </div>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# PLATFORM FEATURES
# --------------------------------------------------

st.subheader("✨ What You Can Explore")

c1, c2, c3 = st.columns(3)

with c1:

    st.markdown(
        """
        <div class="feature-box">
            <div class="feature-icon">🧠</div>
            <div class="feature-title">AI Intelligence</div>
            <div class="feature-text">
                Explore AI-powered healthcare information and intelligent assistance.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with c2:

    st.markdown(
        """
        <div class="feature-box">
            <div class="feature-icon">💊</div>
            <div class="feature-title">Medicine Guide</div>
            <div class="feature-text">
                Search structured medicine information and safety-focused guidance.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with c3:

    st.markdown(
        """
        <div class="feature-box">
            <div class="feature-icon">📊</div>
            <div class="feature-title">Health Analytics</div>
            <div class="feature-text">
                Explore wellness trends, metrics and personalized information.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# --------------------------------------------------
# PLATFORM INFORMATION
# --------------------------------------------------

st.markdown("<br>", unsafe_allow_html=True)

st.markdown(
    """
    <div style="
        text-align:center;
        padding:18px;
        border-radius:18px;
        border:1px solid rgba(128,128,128,0.12);
    ">
        <div style="font-size:22px;">🔬</div>
        <strong>AI Healthcare Intelligence</strong>
        <p style="font-size:13px;opacity:0.65;margin-bottom:0;">
            AI Assistant • Health Analysis • Medicine Intelligence • Analytics
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# REGISTER PAGE
# --------------------------------------------------

st.markdown("<br>", unsafe_allow_html=True)

st.page_link(
    "pages/Register.py",
    label="📝 New to MediMind AI? Create an account",
    use_container_width=True
)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

footer()
