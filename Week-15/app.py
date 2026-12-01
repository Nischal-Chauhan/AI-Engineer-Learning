from datetime import datetime

import streamlit as st

from resume_parser import extract_resume_text
from ai_analyzer import analyze_resume, MODEL_NAME
from report_generator import generate_pdf_report


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="TalentIQ — AI Resume Reviewer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CONSTANTS & THEME PALETTES
# ==========================================

PAGES = ["Dashboard", "Resume Analysis", "Resume Builder"]

THEMES = {
    "Light": {
        "sidebar": "#101B35",
        "sidebar_hover": "rgba(255, 255, 255, 0.08)",
        "sidebar_active": "#2864E8",
        "sidebar_text": "#F8FAFC",
        "sidebar_muted": "#94A3B8",
        "sidebar_border": "rgba(255, 255, 255, 0.12)",
        "primary": "#2864E8",
        "primary_hover": "#174FC7",
        "bg": "#F5F7FB",
        "card": "#FFFFFF",
        "subtle": "#F8FAFF",
        "text": "#172B4D",
        "muted": "#64748B",
        "border": "#E2E8F0",
        "shadow": "0 4px 14px rgba(16, 27, 53, 0.05)",
        "badge_bg": "#EEF4FF",
        "badge_text": "#2864E8",
    },
    "Dark": {
        "sidebar": "#0B1222",
        "sidebar_hover": "rgba(255, 255, 255, 0.07)",
        "sidebar_active": "#3B82F6",
        "sidebar_text": "#F1F5F9",
        "sidebar_muted": "#94A3B8",
        "sidebar_border": "rgba(148, 163, 184, 0.16)",
        "primary": "#3B82F6",
        "primary_hover": "#2563EB",
        "bg": "#0F172A",
        "card": "#1E293B",
        "subtle": "#162032",
        "text": "#F1F5F9",
        "muted": "#94A3B8",
        "border": "#334155",
        "shadow": "0 4px 16px rgba(0, 0, 0, 0.28)",
        "badge_bg": "rgba(59, 130, 246, 0.16)",
        "badge_text": "#93C5FD",
    },
}


# ==========================================
# SESSION STATE & NAVIGATION HELPERS
# ==========================================

def init_session_state():
    """Initialize all TalentIQ session state keys with safe defaults."""
    defaults = {
        "theme": "Light",
        "current_page": "Dashboard",
        "analysis": None,
        "resume_filename": None,
        "analyzed_job_description": "",
        "analysis_history": [],
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

    if st.session_state["theme"] not in THEMES:
        st.session_state["theme"] = "Light"
    if st.session_state["current_page"] not in PAGES:
        st.session_state["current_page"] = "Dashboard"


def navigate_to(page_name):
    """Callback to switch pages cleanly before the next Streamlit rerun."""
    if page_name in PAGES:
        st.session_state["current_page"] = page_name


def load_history_item(index):
    """Restore a historical analysis, filename, and job description."""
    history = st.session_state.get("analysis_history", [])
    if 0 <= index < len(history):
        item = history[index]
        st.session_state["analysis"] = item["analysis"]
        st.session_state["resume_filename"] = item["filename"]
        st.session_state["analyzed_job_description"] = item["job_description"]
        st.session_state["current_page"] = "Resume Analysis"


# ==========================================
# THEME CSS
# ==========================================

def get_theme_css(theme_name):
    """Build CSS custom properties and widget rules for Light or Dark mode."""
    t = THEMES.get(theme_name, THEMES["Light"])

    return f"""
    <style>
    :root {{
        --tiq-sidebar: {t["sidebar"]};
        --tiq-sidebar-hover: {t["sidebar_hover"]};
        --tiq-sidebar-active: {t["sidebar_active"]};
        --tiq-sidebar-text: {t["sidebar_text"]};
        --tiq-sidebar-muted: {t["sidebar_muted"]};
        --tiq-sidebar-border: {t["sidebar_border"]};
        --tiq-primary: {t["primary"]};
        --tiq-primary-hover: {t["primary_hover"]};
        --tiq-bg: {t["bg"]};
        --tiq-card: {t["card"]};
        --tiq-subtle: {t["subtle"]};
        --tiq-text: {t["text"]};
        --tiq-muted: {t["muted"]};
        --tiq-border: {t["border"]};
        --tiq-shadow: {t["shadow"]};
        --tiq-badge-bg: {t["badge_bg"]};
        --tiq-badge-text: {t["badge_text"]};
    }}

    /* App canvas & top header */
    .stApp {{
        background-color: var(--tiq-bg);
        color: var(--tiq-text);
    }}

    [data-testid="stHeader"] {{
        background-color: var(--tiq-bg);
    }}

    .block-container {{
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1380px;
    }}

    /* General text readability */
    .stApp p,
    .stApp li,
    .stApp span,
    .stApp label,
    .stApp h1,
    .stApp h2,
    .stApp h3,
    .stApp h4 {{
        color: var(--tiq-text);
    }}

    .stApp [data-testid="stCaptionContainer"] p {{
        color: var(--tiq-muted);
    }}

    /* Sidebar */
    [data-testid="stSidebar"] {{
        background-color: var(--tiq-sidebar);
        border-right: 1px solid var(--tiq-sidebar-border);
    }}

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label {{
        color: var(--tiq-sidebar-text);
    }}

    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {{
        color: var(--tiq-sidebar-muted);
    }}

    [data-testid="stSidebar"] hr {{
        border-color: var(--tiq-sidebar-border);
    }}

    /* Sidebar navigation radio */
    [data-testid="stSidebar"] [role="radiogroup"] {{
        gap: 6px;
    }}

    [data-testid="stSidebar"] [role="radiogroup"] label {{
        padding: 8px 12px;
        border-radius: 8px;
        transition: background-color 0.15s ease;
    }}

    [data-testid="stSidebar"] [role="radiogroup"] label:hover {{
        background-color: var(--tiq-sidebar-hover);
    }}

    /* Sidebar theme segmented control */
    [data-testid="stSidebar"] [data-baseweb="button-group"] {{
        background-color: rgba(255, 255, 255, 0.08) !important;
        border-radius: 8px;
        padding: 2px;
    }}

    [data-testid="stSidebar"] [data-baseweb="button-group"] button,
    [data-testid="stSidebar"] [data-baseweb="button-group"] button p,
    [data-testid="stSidebar"] [data-baseweb="button-group"] button span {{
        color: var(--tiq-sidebar-text) !important;
        background-color: transparent !important;
        border: none !important;
        border-radius: 6px !important;
    }}

    [data-testid="stSidebar"] [data-baseweb="button-group"] button[aria-checked="true"],
    [data-testid="stSidebar"] [data-baseweb="button-group"] button[aria-pressed="true"],
    [data-testid="stSidebar"] [data-testid="stBaseButton-segmented_controlActive"] {{
        background-color: var(--tiq-sidebar-active) !important;
        color: #FFFFFF !important;
    }}

    [data-testid="stSidebar"] [data-baseweb="button-group"] button[aria-checked="true"] p,
    [data-testid="stSidebar"] [data-baseweb="button-group"] button[aria-pressed="true"] p,
    [data-testid="stSidebar"] [data-testid="stBaseButton-segmented_controlActive"] p {{
        color: #FFFFFF !important;
    }}

    /* TalentIQ Brand Header */
    .tiq-brand {{
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 4px 0 8px 0;
    }}

    .tiq-logo-mark {{
        width: 34px;
        height: 34px;
        border-radius: 9px;
        background-color: var(--tiq-primary);
        color: #FFFFFF !important;
        font-weight: 800;
        font-size: 16px;
        display: flex;
        align-items: center;
        justify-content: center;
        letter-spacing: -0.5px;
    }}

    .tiq-brand-name {{
        font-size: 20px;
        font-weight: 800;
        color: var(--tiq-sidebar-text) !important;
        line-height: 1.1;
    }}

    .tiq-brand-sub {{
        font-size: 11px;
        color: var(--tiq-sidebar-muted) !important;
        letter-spacing: 0.4px;
        text-transform: uppercase;
    }}

    .tiq-sidebar-label {{
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.8px;
        text-transform: uppercase;
        color: var(--tiq-sidebar-muted) !important;
        margin-bottom: 6px;
    }}

    /* Page headers */
    .tiq-page-title {{
        font-size: 32px;
        font-weight: 800;
        color: var(--tiq-text);
        letter-spacing: -0.7px;
        margin-bottom: 4px;
    }}

    .tiq-page-subtitle {{
        font-size: 15px;
        color: var(--tiq-muted);
        margin-bottom: 24px;
    }}

    /* Welcome card */
    .tiq-welcome-card {{
        background: var(--tiq-card);
        border: 1px solid var(--tiq-border);
        border-radius: 14px;
        padding: 24px 28px;
        box-shadow: var(--tiq-shadow);
        margin-bottom: 20px;
    }}

    .tiq-welcome-title {{
        font-size: 24px;
        font-weight: 800;
        color: var(--tiq-text);
        letter-spacing: -0.4px;
        margin-bottom: 6px;
    }}

    .tiq-welcome-desc {{
        font-size: 14px;
        color: var(--tiq-muted);
        margin-bottom: 12px;
    }}

    .tiq-pill {{
        display: inline-block;
        background: var(--tiq-badge-bg);
        color: var(--tiq-badge-text) !important;
        font-size: 12px;
        font-weight: 600;
        padding: 4px 10px;
        border-radius: 999px;
    }}

    /* KPI cards */
    .tiq-kpi-card {{
        background: var(--tiq-card);
        padding: 20px 22px;
        border-radius: 14px;
        border: 1px solid var(--tiq-border);
        box-shadow: var(--tiq-shadow);
        min-height: 152px;
        height: 100%;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }}

    .tiq-kpi-label {{
        color: var(--tiq-muted);
        font-size: 13px;
        font-weight: 600;
        min-height: 36px;
        display: flex;
        align-items: flex-start;
    }}

    .tiq-kpi-value {{
        color: var(--tiq-text);
        font-size: 30px;
        font-weight: 800;
        margin: 8px 0 4px 0;
        line-height: 1.15;
    }}

    .tiq-kpi-caption {{
        color: var(--tiq-muted);
        font-size: 12px;
    }}

    /* Section headings */
    .section-heading {{
        color: var(--tiq-text);
        font-size: 20px;
        font-weight: 750;
        margin-bottom: 4px;
    }}

    .section-description {{
        color: var(--tiq-muted);
        font-size: 13px;
        margin-bottom: 14px;
    }}

    /* Empty state & placeholder cards */
    .tiq-empty-card {{
        background: var(--tiq-card);
        border: 1px dashed var(--tiq-border);
        border-radius: 14px;
        padding: 36px 24px;
        text-align: center;
        box-shadow: var(--tiq-shadow);
    }}

    .tiq-empty-title {{
        font-size: 18px;
        font-weight: 700;
        color: var(--tiq-text);
        margin-bottom: 6px;
    }}

    .tiq-empty-desc {{
        font-size: 14px;
        color: var(--tiq-muted);
        max-width: 480px;
        margin: 0 auto 12px auto;
    }}

    /* Bordered containers */
    [data-testid="stVerticalBlockBorderWrapper"] {{
        background-color: var(--tiq-card);
        border-color: var(--tiq-border) !important;
        border-radius: 14px;
    }}

    /* Primary & secondary buttons */
    .stButton > button,
    .stDownloadButton > button {{
        background-color: var(--tiq-primary) !important;
        color: #FFFFFF !important;
        border: 1px solid var(--tiq-primary) !important;
        border-radius: 10px;
        min-height: 42px;
        font-weight: 600;
        transition: background-color 0.15s ease;
    }}

    .stButton > button p,
    .stButton > button span,
    .stDownloadButton > button p,
    .stDownloadButton > button span {{
        color: #FFFFFF !important;
    }}

    .stButton > button:hover,
    .stDownloadButton > button:hover {{
        background-color: var(--tiq-primary-hover) !important;
        border-color: var(--tiq-primary-hover) !important;
        color: #FFFFFF !important;
    }}

    .stButton > button[kind="secondary"] {{
        background-color: var(--tiq-card) !important;
        color: var(--tiq-text) !important;
        border: 1px solid var(--tiq-border) !important;
    }}

    .stButton > button[kind="secondary"] p,
    .stButton > button[kind="secondary"] span {{
        color: var(--tiq-text) !important;
    }}

    .stButton > button[kind="secondary"]:hover {{
        background-color: var(--tiq-subtle) !important;
        border-color: var(--tiq-primary) !important;
        color: var(--tiq-primary) !important;
    }}

    .stButton > button[kind="secondary"]:hover p,
    .stButton > button[kind="secondary"]:hover span {{
        color: var(--tiq-primary) !important;
    }}

    /* File uploader */
    [data-testid="stFileUploader"] {{
        background-color: var(--tiq-subtle);
        border: 1px dashed var(--tiq-border);
        border-radius: 12px;
        padding: 12px;
    }}

    [data-testid="stFileUploader"] section {{
        background-color: var(--tiq-subtle) !important;
        border: none !important;
    }}

    [data-testid="stFileUploader"] section * {{
        color: var(--tiq-text) !important;
    }}

    [data-testid="stFileUploaderDropzone"] button {{
        background-color: var(--tiq-card) !important;
        color: var(--tiq-primary) !important;
        border: 1px solid var(--tiq-border) !important;
        border-radius: 8px !important;
        min-height: 36px;
    }}

    [data-testid="stFileUploader"] [data-testid="stTooltipIcon"] svg {{
        color: var(--tiq-muted) !important;
        fill: var(--tiq-muted) !important;
    }}

    /* Text area & inputs */
    [data-testid="stTextArea"] textarea,
    [data-testid="stTextInput"] input {{
        background-color: var(--tiq-card) !important;
        color: var(--tiq-text) !important;
        border: 1px solid var(--tiq-border) !important;
        border-radius: 10px !important;
        font-size: 14px !important;
    }}

    [data-testid="stTextArea"] textarea::placeholder,
    [data-testid="stTextInput"] input::placeholder {{
        color: var(--tiq-muted) !important;
        opacity: 1 !important;
    }}

    /* Tabs, Expanders, Select boxes, Alerts */
    [data-baseweb="tab-list"] {{
        border-bottom: 1px solid var(--tiq-border);
    }}

    [data-baseweb="tab"] {{
        color: var(--tiq-muted) !important;
    }}

    [data-baseweb="tab"][aria-selected="true"] {{
        color: var(--tiq-primary) !important;
    }}

    [data-testid="stExpander"] {{
        background-color: var(--tiq-card);
        border: 1px solid var(--tiq-border);
        border-radius: 12px;
    }}

    [data-baseweb="select"] > div {{
        background-color: var(--tiq-card) !important;
        color: var(--tiq-text) !important;
        border-color: var(--tiq-border) !important;
    }}

    [data-testid="stAlert"],
    [data-testid="stAlert"] > div {{
        background-color: var(--tiq-subtle) !important;
        color: var(--tiq-text) !important;
        border: 1px solid var(--tiq-border) !important;
        border-radius: 10px;
    }}

    [data-testid="stAlert"] p,
    [data-testid="stAlert"] span {{
        color: var(--tiq-text) !important;
    }}

    /* Footer */
    .footer-text {{
        text-align: center;
        color: var(--tiq-muted);
        font-size: 12px;
        padding-top: 28px;
        border-top: 1px solid var(--tiq-border);
        margin-top: 32px;
    }}
    </style>
    """


# ==========================================
# SHARED UI COMPONENTS
# ==========================================

def render_sidebar():
    """Render the TalentIQ sidebar with navigation, theme switch, and info."""
    with st.sidebar:
        st.markdown(
            """
            <div class="tiq-brand">
                <div class="tiq-logo-mark">TI</div>
                <div>
                    <div class="tiq-brand-name">TalentIQ</div>
                    <div class="tiq-brand-sub">AI Resume Reviewer</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.divider()

        st.markdown('<div class="tiq-sidebar-label">Workspace</div>', unsafe_allow_html=True)
        st.radio(
            "Navigation",
            PAGES,
            key="current_page",
            label_visibility="collapsed",
        )

        st.divider()

        st.markdown('<div class="tiq-sidebar-label">Appearance</div>', unsafe_allow_html=True)
        st.radio(
            "Theme",
            ["Light", "Dark"],
            key="theme",
            horizontal=True,
            label_visibility="collapsed",
        )

        st.divider()

        st.markdown('<div class="tiq-sidebar-label">System</div>', unsafe_allow_html=True)
        st.caption("Personal Workspace")
        st.caption(f"Model: {MODEL_NAME}")
        st.caption("TalentIQ v1.1.0")


def render_page_header(title, subtitle):
    """Render a consistent SaaS page header."""
    st.markdown(f'<div class="tiq-page-title">{title}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="tiq-page-subtitle">{subtitle}</div>', unsafe_allow_html=True)


def render_footer():
    """Render the application footer."""
    st.markdown(
        """
        <div class="footer-text">
            TalentIQ — AI Resume Reviewer | Built with Python, Streamlit and Gemini AI
        </div>
        """,
        unsafe_allow_html=True,
    )


def display_results(title, items):
    """Render a titled list of analysis items inside a card."""
    st.markdown(f"### {title}")

    if isinstance(items, str):
        items = [items]

    if items:
        for item in items:
            st.markdown(f"- {item}")
    else:
        st.caption("No information available.")


# ==========================================
# PAGES
# ==========================================

def render_dashboard():
    """Render the TalentIQ Dashboard with KPIs, session history, and empty state."""
    render_page_header(
        "Dashboard",
        "Overview of your resume evaluations and session insights."
    )

    history = st.session_state.get("analysis_history", [])
    latest = history[0] if history else None

    # Welcome Banner
    with st.container(border=True):
        welcome_col, cta_col = st.columns([3, 1], vertical_alignment="center")
        with welcome_col:
            st.markdown(
                f"""
                <div class="tiq-welcome-title">Welcome to TalentIQ</div>
                <div class="tiq-welcome-desc">
                    AI Resume Reviewer — Evaluate resume alignment against target roles,
                    uncover skill gaps, and export structured PDF reports.
                </div>
                <span class="tiq-pill">Gemini Model: {MODEL_NAME}</span>
                """,
                unsafe_allow_html=True,
            )
        with cta_col:
            st.button(
                "New Analysis",
                type="primary",
                use_container_width=True,
                on_click=navigate_to,
                args=("Resume Analysis",),
                key="dashboard_new_analysis",
            )

    st.write("")

    # Four KPI Cards (real session data or neutral placeholders)
    if latest:
        score_val = f"{latest['match_score']} / 100"
        score_cap = latest["job_title"]
        matched_val = str(latest["matched_count"])
        matched_cap = "Demonstrated skills matched"
        missing_val = str(latest["missing_count"])
        missing_cap = "Target role gaps identified"
    else:
        score_val = "--"
        score_cap = "No analysis run yet"
        matched_val = "--"
        matched_cap = "Waiting for first evaluation"
        missing_val = "--"
        missing_cap = "Waiting for first evaluation"

    runs_val = str(len(history))
    runs_cap = "Completed in this session"

    kpi1, kpi2, kpi3, kpi4 = st.columns(4)

    with kpi1:
        st.markdown(
            f"""
            <div class="tiq-kpi-card">
                <div class="tiq-kpi-label">Latest Match Score</div>
                <div class="tiq-kpi-value">{score_val}</div>
                <div class="tiq-kpi-caption">{score_cap}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with kpi2:
        st.markdown(
            f"""
            <div class="tiq-kpi-card">
                <div class="tiq-kpi-label">Matched Skills</div>
                <div class="tiq-kpi-value">{matched_val}</div>
                <div class="tiq-kpi-caption">{matched_cap}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with kpi3:
        st.markdown(
            f"""
            <div class="tiq-kpi-card">
                <div class="tiq-kpi-label">Missing Skills</div>
                <div class="tiq-kpi-value">{missing_val}</div>
                <div class="tiq-kpi-caption">{missing_cap}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with kpi4:
        st.markdown(
            f"""
            <div class="tiq-kpi-card">
                <div class="tiq-kpi-label">Analyses Run (Session)</div>
                <div class="tiq-kpi-value">{runs_val}</div>
                <div class="tiq-kpi-caption">{runs_cap}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("")
    st.markdown('<div class="section-heading">Recent Analyses</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-description">Temporary history from your current session.</div>',
        unsafe_allow_html=True,
    )

    if history:
        for idx, item in enumerate(history):
            with st.container(border=True):
                c1, c2, c3, c4 = st.columns([3, 3, 1.5, 1.5], vertical_alignment="center")
                with c1:
                    st.markdown(f"**{item['filename']}**")
                    st.caption(f"Analyzed at {item['timestamp']}")
                with c2:
                    st.markdown(f"**{item['job_title']}**")
                    st.caption(
                        f"{item['matched_count']} matched · {item['missing_count']} missing"
                    )
                with c3:
                    st.markdown(f"**{item['match_score']} / 100**")
                    st.caption("Match Score")
                with c4:
                    st.button(
                        "View",
                        key=f"view_history_{idx}",
                        type="secondary",
                        use_container_width=True,
                        on_click=load_history_item,
                        args=(idx,),
                    )
    else:
        st.markdown(
            """
            <div class="tiq-empty-card">
                <div class="tiq-empty-title">No analyses in this session yet</div>
                <div class="tiq-empty-desc">
                    Upload a PDF or DOCX resume and compare it against a target job description
                    to see your match score, skill gaps, and tailored recommendations.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.write("")
        _, btn_col, _ = st.columns([1.1, 1.8, 1.1])
        with btn_col:
            st.button(
                "Go to Resume Analysis",
                type="primary",
                use_container_width=True,
                on_click=navigate_to,
                args=("Resume Analysis",),
                key="empty_state_cta",
            )


def render_resume_analysis():
    """Render the Resume Analysis page preserving all existing backend behavior."""
    render_page_header(
        "Resume Analysis",
        "Upload your resume and target job description to generate an AI evaluation and PDF report."
    )

    analysis = st.session_state.get("analysis")

    # Summary KPI strip
    if analysis:
        match_score = analysis["match_score"]
        matched_count = len(analysis["matched_skills"])
        missing_count = len(analysis["missing_skills"])
    else:
        match_score = "--"
        matched_count = "--"
        missing_count = "--"

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            f"""
            <div class="tiq-kpi-card">
                <div class="tiq-kpi-label">Resume Match Score</div>
                <div class="tiq-kpi-value">{match_score} / 100</div>
                <div class="tiq-kpi-caption">
                    {"Gemini AI analysis completed" if analysis else "Waiting for resume analysis"}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            f"""
            <div class="tiq-kpi-card">
                <div class="tiq-kpi-label">Matched Skills</div>
                <div class="tiq-kpi-value">{matched_count}</div>
                <div class="tiq-kpi-caption">Skills matching your job description</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            f"""
            <div class="tiq-kpi-card">
                <div class="tiq-kpi-label">Missing Skills</div>
                <div class="tiq-kpi-value">{missing_count}</div>
                <div class="tiq-kpi-caption">Areas to improve</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("")

    # Resume & Job Description Input Section
    left, right = st.columns([1, 1], gap="large")

    with left:
        st.markdown('<div class="section-heading">📄 Upload Your Resume</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="section-description">Upload your existing resume to get started.</div>',
            unsafe_allow_html=True,
        )

        uploaded_file = st.file_uploader(
            "Choose your resume",
            type=["pdf", "docx"],
            help="Supported formats: PDF and DOCX",
        )

        if uploaded_file:
            st.success(f"Resume uploaded: {uploaded_file.name}")

    with right:
        st.markdown('<div class="section-heading">💼 Target Job Description</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="section-description">Paste the job description you want to target.</div>',
            unsafe_allow_html=True,
        )

        job_description = st.text_area(
            "Job description",
            value=st.session_state.get("analyzed_job_description", ""),
            height=175,
            placeholder=(
                "Paste the job description here...\n\n"
                "Example: Python, Machine Learning, SQL, Data Analysis..."
            ),
            label_visibility="collapsed",
        )

    st.write("")

    # Analyze Button
    if st.button("✨ Analyze My Resume", use_container_width=True):
        if uploaded_file is None:
            st.warning("Please upload your resume first.")
        elif not job_description.strip():
            st.warning("Please enter a job description.")
        else:
            try:
                with st.spinner("Gemini AI is analysing your resume..."):
                    resume_text = extract_resume_text(uploaded_file)

                    if not resume_text.strip():
                        st.warning("No readable text found in your resume.")
                    else:
                        new_analysis = analyze_resume(resume_text, job_description)

                        st.session_state["analysis"] = new_analysis
                        st.session_state["resume_filename"] = uploaded_file.name
                        st.session_state["analyzed_job_description"] = job_description

                        history_entry = {
                            "filename": uploaded_file.name,
                            "job_title": new_analysis.get("job_title") or "Not specified",
                            "match_score": new_analysis["match_score"],
                            "matched_count": len(new_analysis["matched_skills"]),
                            "missing_count": len(new_analysis["missing_skills"]),
                            "timestamp": datetime.now().strftime("%I:%M %p"),
                            "analysis": new_analysis,
                            "job_description": job_description,
                        }
                        st.session_state["analysis_history"].insert(0, history_entry)

                        st.rerun()

            except Exception as error:
                error_message = str(error)
                if "429" in error_message or "quota" in error_message.lower():
                    st.error(
                        "Gemini API quota or rate limit reached. "
                        "Please wait and try again."
                    )
                else:
                    st.error(f"Resume analysis failed: {error}")

    # Results Section
    st.write("")
    st.divider()

    st.markdown('<div class="section-heading">📊 Resume Analysis Overview</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-description">Your AI-generated resume insights and recommendations.</div>',
        unsafe_allow_html=True,
    )

    analysis = st.session_state.get("analysis")

    if analysis:
        active_file = st.session_state.get("resume_filename") or "Resume"
        active_role = analysis.get("job_title") or "Not specified"
        st.caption(f"Showing results for **{active_file}** · Target Role: **{active_role}**")

        skill_col1, skill_col2 = st.columns(2, gap="large")
        with skill_col1:
            with st.container(border=True):
                display_results("✅ Matched Skills", analysis.get("matched_skills", []))

        with skill_col2:
            with st.container(border=True):
                display_results("❌ Missing Skills", analysis.get("missing_skills", []))

        st.write("")

        strength_col, weakness_col = st.columns(2, gap="large")
        with strength_col:
            with st.container(border=True):
                display_results("💪 Strengths", analysis.get("strengths", []))

        with weakness_col:
            with st.container(border=True):
                display_results("⚠️ Weaknesses", analysis.get("weaknesses", []))

        st.write("")

        with st.container(border=True):
            display_results("🚀 Recommendations", analysis.get("recommendations", []))

        # PDF Report Download
        st.write("")
        st.divider()

        st.markdown('<div class="section-heading">📄 Download Your Analysis Report</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="section-description">'
            "Download a professionally formatted PDF report containing your resume analysis and recommendations."
            "</div>",
            unsafe_allow_html=True,
        )

        try:
            pdf_report = generate_pdf_report(
                resume_filename=st.session_state.get("resume_filename", "Resume"),
                analysis=analysis,
                job_description=st.session_state.get("analyzed_job_description", ""),
            )

            st.download_button(
                label="📥 Download PDF Report",
                data=pdf_report,
                file_name="AI_Resume_Analysis_Report.pdf",
                mime="application/pdf",
                use_container_width=True,
            )

        except Exception as error:
            st.error(f"PDF report generation failed: {error}")

    else:
        st.info(
            "Upload your resume, enter a job description, "
            "and click Analyze My Resume to see your AI-generated insights."
        )


def render_resume_builder():
    """Render a clean Phase 1 placeholder for the upcoming Resume Builder."""
    render_page_header(
        "Resume Builder",
        "Structured resume drafting and ATS-ready formatting."
    )

    st.markdown(
        """
        <div class="tiq-empty-card">
            <span class="tiq-pill">Coming Soon — Phase 2+</span>
            <div class="tiq-empty-title" style="margin-top: 14px;">
                TalentIQ Resume Builder
            </div>
            <div class="tiq-empty-desc">
                This workspace will let you draft structured resume sections, tailor bullet points
                using your analysis recommendations, and export clean ATS-friendly resumes.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")
    _, col_a, col_b, _ = st.columns([0.5, 1.5, 1.5, 0.5])
    with col_a:
        st.button(
            "Back to Dashboard",
            type="secondary",
            use_container_width=True,
            on_click=navigate_to,
            args=("Dashboard",),
            key="builder_to_dashboard",
        )
    with col_b:
        st.button(
            "Go to Resume Analysis",
            type="primary",
            use_container_width=True,
            on_click=navigate_to,
            args=("Resume Analysis",),
            key="builder_to_analysis",
        )


# ==========================================
# MAIN APPLICATION ROUTER
# ==========================================

init_session_state()
st.markdown(get_theme_css(st.session_state["theme"]), unsafe_allow_html=True)

render_sidebar()

current_page = st.session_state["current_page"]

if current_page == "Dashboard":
    render_dashboard()
elif current_page == "Resume Analysis":
    render_resume_analysis()
else:
    render_resume_builder()

render_footer()
