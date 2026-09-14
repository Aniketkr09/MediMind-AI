import streamlit as st

from utils.ui import (
    load_css,
    hero,
    card,
    metric_card,
    feature_card,
    health_status,
    footer,
)

from utils.session import (
    init_session,
    is_logged_in,
    logout_session,
)

st.set_page_config(
    page_title="MediMind AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

init_session()
load_css()


def navigation():
    with st.sidebar:
        st.markdown(
            """
            <div style="text-align:center;padding:10px 0 20px 0;">
                <div style="font-size:42px;">🧠</div>
                <h2 style="margin:0;">MediMind AI</h2>
                <p style="opacity:0.7;font-size:13px;">
                    Intelligent Healthcare Assistant
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.divider()

        if is_logged_in():
            st.page_link(
                "app.py",
                label="Dashboard",
                icon="🏠",
            )

            st.page_link(
                "pages/AI_Health_Analysis.py",
                label="AI Health Analysis",
                icon="🩺",
            )

            st.page_link(
                "pages/AI_Assistant.py",
                label="AI Assistant",
                icon="🤖",
            )

            st.page_link(
                "pages/Medicine_Guide.py",
                label="Medicine Guide",
                icon="💊",
            )

            st.page_link(
                "pages/Analytics.py",
                label="Analytics",
                icon="📊",
            )

            st.divider()

            username = st.session_state.get("username", "User")

            st.markdown(
                f"""
                <div style="
                    padding:12px;
                    border-radius:12px;
                    background:rgba(255,255,255,0.05);
                    margin-bottom:10px;
                ">
                    <div style="font-size:12px;opacity:0.65;">
                        Logged in as
                    </div>
                    <div style="font-weight:600;">
                        👤 {username}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if st.button(
                "🚪 Logout",
                use_container_width=True,
            ):
                logout_session()
                st.rerun()

        else:
            st.page_link(
                "pages/Login.py",
                label="Login",
                icon="🔐",
            )

            st.page_link(
                "pages/Register.py",
                label="Create Account",
                icon="📝",
            )

        st.divider()

        st.markdown(
            """
            <div style="text-align:center;font-size:12px;opacity:0.6;">
                <p>AI-powered healthcare assistance</p>
                <p>Educational purposes only</p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def logged_in_dashboard():
    username = st.session_state.get("username", "User")

    st.markdown(
        f"""
        <div style="
            padding:24px;
            border-radius:18px;
            background:linear-gradient(
                135deg,
                rgba(0,150,136,0.12),
                rgba(33,150,243,0.08)
            );
            border:1px solid rgba(255,255,255,0.08);
            margin-bottom:25px;
        ">
            <h2 style="margin:0;">
                Welcome back, {username} 👋
            </h2>
            <p style="margin:8px 0 0 0;opacity:0.7;">
                Your intelligent healthcare dashboard is ready.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("## 📊 Health Intelligence Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        metric_card(
            "AI Analysis",
            "Ready",
            "🧠",
        )

    with col2:
        metric_card(
            "Medicine Guide",
            "Available",
            "💊",
        )

    with col3:
        metric_card(
            "AI Assistant",
            "Online",
            "🤖",
        )

    with col4:
        metric_card(
            "Analytics",
            "Active",
            "📈",
        )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("## 🚀 AI Healthcare Tools")

    col1, col2, col3 = st.columns(3)

    with col1:
        feature_card(
            "AI Health Analysis",
            "Analyze health-related information using intelligent AI-powered workflows.",
            "🩺",
        )

        st.page_link(
            "pages/AI_Health_Analysis.py",
            label="Open Health Analysis →",
            icon="🩺",
        )

    with col2:
        feature_card(
            "AI Health Assistant",
            "Interact with MediMind AI for educational healthcare information.",
            "🤖",
        )

        st.page_link(
            "pages/AI_Assistant.py",
            label="Open AI Assistant →",
            icon="🤖",
        )

    with col3:
        feature_card(
            "Medicine Guide",
            "Explore medicine information, categories and safety guidance.",
            "💊",
        )

        st.page_link(
            "pages/Medicine_Guide.py",
            label="Open Medicine Guide →",
            icon="💊",
        )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("## 🔬 MediMind AI Architecture")

    st.markdown(
        """
        <div style="
            padding:25px;
            border-radius:18px;
            background:rgba(255,255,255,0.03);
            border:1px solid rgba(255,255,255,0.08);
        ">

        <div style="
            display:flex;
            justify-content:space-between;
            align-items:center;
            gap:10px;
            flex-wrap:wrap;
            text-align:center;
        ">

        <div style="flex:1;min-width:130px;">
            <div style="font-size:32px;">👤</div>
            <strong>User</strong>
            <p style="font-size:12px;opacity:0.65;">
                Health Input
            </p>
        </div>

        <div style="font-size:25px;">→</div>

        <div style="flex:1;min-width:130px;">
            <div style="font-size:32px;">🧠</div>
            <strong>AI Engine</strong>
            <p style="font-size:12px;opacity:0.65;">
                Intelligence Layer
            </p>
        </div>

        <div style="font-size:25px;">→</div>

        <div style="flex:1;min-width:130px;">
            <div style="font-size:32px;">📊</div>
            <strong>Analysis</strong>
            <p style="font-size:12px;opacity:0.65;">
                Data Processing
            </p>
        </div>

        <div style="font-size:25px;">→</div>

        <div style="flex:1;min-width:130px;">
            <div style="font-size:32px;">💡</div>
            <strong>Insights</strong>
            <p style="font-size:12px;opacity:0.65;">
                Educational Output
            </p>
        </div>

        </div>

        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("## 🛡️ Safety First")

    health_status(
        "MediMind AI provides educational information and does not replace a qualified healthcare professional."
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("## ✨ Why MediMind AI?")

    col1, col2 = st.columns(2)

    with col1:
        card(
            "🤖 AI-Powered",
            "Uses artificial intelligence concepts to make healthcare information easier to understand and explore.",
        )

        card(
            "📚 Knowledge Assistant",
            "Provides structured educational information about health topics and medicines.",
        )

    with col2:
        card(
            "📊 Data Insights",
            "Transforms available information into useful visual insights and analytics.",
        )

        card(
            "🔐 User-Centric",
            "Designed with authentication, navigation and personalized dashboard workflows.",
        )


def public_dashboard():
    st.markdown(
        """
        <div style="
            text-align:center;
            padding:45px 20px 30px 20px;
        ">
            <div style="font-size:70px;">🧠</div>

            <h1 style="
                font-size:48px;
                margin:10px 0;
            ">
                MediMind AI
            </h1>

            <p style="
                font-size:20px;
                opacity:0.7;
                max-width:750px;
                margin:auto;
            ">
                An intelligent healthcare assistant designed to help users
                explore health information, medicine knowledge and AI-powered
                insights.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.page_link(
            "pages/Login.py",
            label="🔐 Login to MediMind AI",
            use_container_width=True,
        )

    with col2:
        st.page_link(
            "pages/Register.py",
            label="📝 Create Free Account",
            use_container_width=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("## 🌟 Intelligent Healthcare Platform")

    col1, col2, col3 = st.columns(3)

    with col1:
        feature_card(
            "AI Health Analysis",
            "Explore AI-powered health information workflows.",
            "🩺",
        )

    with col2:
        feature_card(
            "Medicine Intelligence",
            "Search and explore medicine-related educational information.",
            "💊",
        )

    with col3:
        feature_card(
            "Health Analytics",
            "Visualize and understand healthcare-related information.",
            "📊",
        )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("## 🔥 Platform Capabilities")

    capabilities = [
        (
            "🧠",
            "Artificial Intelligence",
            "AI-focused healthcare assistance and intelligent information processing.",
        ),
        (
            "💊",
            "Medicine Knowledge",
            "Structured medicine information and safety-focused educational guidance.",
        ),
        (
            "📈",
            "Analytics",
            "Interactive data visualization and health information insights.",
        ),
        (
            "🔐",
            "Authentication",
            "Secure user-oriented application workflow with login and registration.",
        ),
        (
            "⚡",
            "Modern Interface",
            "Responsive Streamlit interface designed for a professional experience.",
        ),
        (
            "🚀",
            "Scalable Architecture",
            "Modular pages and utilities designed for future AI integrations.",
        ),
    ]

    for icon, title, description in capabilities:
        col1, col2 = st.columns([1, 8])

        with col1:
            st.markdown(
                f"""
                <div style="
                    font-size:30px;
                    text-align:center;
                    padding-top:5px;
                ">
                    {icon}
                </div>
                """,
                unsafe_allow_html=True,
            )

        with col2:
            card(
                title,
                description,
            )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("## 🔬 How MediMind AI Works")

    steps = [
        ("01", "User Input", "User provides a health-related query or information."),
        ("02", "AI Processing", "The application processes the information through its AI workflow."),
        ("03", "Knowledge Layer", "Relevant healthcare or medicine information is retrieved."),
        ("04", "Insight Generation", "The system presents structured educational insights."),
    ]

    for number, title, description in steps:
        col1, col2, col3 = st.columns([1, 2, 6])

        with col1:
            st.markdown(
                f"""
                <div style="
                    font-size:28px;
                    font-weight:800;
                    text-align:center;
                ">
                    {number}
                </div>
                """,
                unsafe_allow_html=True,
            )

        with col2:
            st.markdown(
                f"""
                <div style="
                    font-weight:700;
                    padding-top:8px;
                ">
                    {title}
                </div>
                """,
                unsafe_allow_html=True,
            )

        with col3:
            st.markdown(
                f"""
                <div style="
                    opacity:0.7;
                    padding-top:8px;
                ">
                    {description}
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<br>", unsafe_allow_html=True)

    health_status(
        "MediMind AI is an educational healthcare application. It is not a doctor, diagnostic system, or substitute for professional medical advice."
    )


navigation()

hero(
    "MediMind AI",
    "Intelligent Healthcare Assistant",
    "AI-powered healthcare information, medicine intelligence and personalized insights.",
)

logged_in = is_logged_in()

if logged_in:
    logged_in_dashboard()

if not logged_in:
    public_dashboard()

footer()
