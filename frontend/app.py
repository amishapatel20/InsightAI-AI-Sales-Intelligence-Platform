from pathlib import Path
import streamlit as st

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="InsightAI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =====================================================
# LOAD GLOBAL CSS
# =====================================================

BASE_DIR = Path(__file__).parent
CSS_FILE = BASE_DIR / "assets" / "style.css"

if CSS_FILE.exists():
    
    st.success(f"✅ CSS Loaded: {CSS_FILE}")

    st.markdown(
        f"<style>{CSS_FILE.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True,
    )

else:

    st.error(f"❌ CSS NOT FOUND: {CSS_FILE}")

# =====================================================
# IMPORT COMPONENTS
# =====================================================

from components.sidebar import render_sidebar
from components.navbar import render_navbar

from views.dashboard import show_dashboard
from views.analytics import show_analytics
from views.ai_chat import show_ai_chat
from views.reports import show_reports

# =====================================================
# SESSION STATE
# =====================================================

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"

# =====================================================
# LAYOUT
# =====================================================

render_sidebar()
render_navbar()

# =====================================================
# ROUTING
# =====================================================

PAGE_ROUTES = {
    "Dashboard": show_dashboard,
    "Analytics": show_analytics,
    "AI": show_ai_chat,
    "Reports": show_reports,
}

current_page = st.session_state.get("page", "Dashboard")

try:
    PAGE_ROUTES.get(current_page, show_dashboard)()

except Exception as e:
    st.error("An unexpected error occurred.")
    st.exception(e)