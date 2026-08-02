import streamlit as st


def render_sidebar():
    """
    Professional application sidebar.
    """

    with st.sidebar:

        st.markdown(
            """
            <div style="text-align:center;padding:10px 0 25px 0;">
                <h1 style="margin-bottom:0;color:#3B82F6;">
                    🧠 InsightAI
                </h1>
                <p style="color:#94A3B8;font-size:13px;">
                    AI Sales Intelligence Platform
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown('<p class="sidebar-label">LEADERSHIP</p>', unsafe_allow_html=True)

        if "page" not in st.session_state:
            st.session_state.page = "Dashboard"

        pages = {
            "⌂  Executive Overview": "Dashboard",
            "↗  Commercial Performance": "Analytics",
            "✦  AI Strategy Studio": "AI",
            "▣  Board Reporting": "Reports",
        }

        for label, value in pages.items():

            if st.button(
                label,
                use_container_width=True,
                key=f"sidebar_{value}"
            ):
                st.session_state.page = value

        st.markdown("---")
        st.markdown('<p class="sidebar-label">PLATFORM</p>', unsafe_allow_html=True)
        st.caption("InsightAI Command Center")
        st.caption("Live sales intelligence")