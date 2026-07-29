from datetime import datetime
import streamlit as st


def render_navbar():

    today = datetime.now().strftime("%A, %d %B %Y")

    left, right = st.columns([5, 2])

    with left:

        st.markdown(
            f"""
            <div style="padding-top:10px">

            <h2 style="
            margin-bottom:0;
            color:white;
            ">
            Welcome back 👋
            </h2>

            <p style="
            color:#94A3B8;
            margin-top:5px;
            ">
            {today}
            </p>

            </div>
            """,
            unsafe_allow_html=True
        )

    with right:

        st.markdown(
            """
            <div style="
            text-align:right;
            padding-top:20px;
            font-size:18px;
            ">

            🔔 &nbsp;&nbsp; 👤

            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("---")