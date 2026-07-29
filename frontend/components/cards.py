import streamlit as st


# =====================================================
# FORMAT HELPERS
# =====================================================

def format_number(value):

    try:
        value = float(value)
    except Exception:
        return str(value)

    if value >= 1_000_000_000:
        return f"{value/1_000_000_000:.2f}B"

    if value >= 1_000_000:
        return f"{value/1_000_000:.2f}M"

    if value >= 1_000:
        return f"{value/1_000:.1f}K"

    return f"{value:,.0f}"


def format_currency(value):

    try:
        value = float(value)
    except Exception:
        return str(value)

    if value >= 1_000_000:
        return f"${value/1_000_000:.2f}M"

    if value >= 1_000:
        return f"${value/1_000:.1f}K"

    return f"${value:,.2f}"


# =====================================================
# KPI CARD
# =====================================================

def metric_card(
    title,
    value,
    icon="📊",
    change=None,
    currency=False,
    subtitle=None,
):

    if currency:
        value = format_currency(value)
    else:
        value = format_number(value)

    change_html = ""

    if change is not None:

        color = "#22C55E"
        arrow = "▲"

        if isinstance(change, (int, float)):

            if change < 0:
                color = "#EF4444"
                arrow = "▼"

            change_html = f"""
            <div style="
                margin-top:8px;
                font-size:14px;
                color:{color};
                font-weight:600;
            ">
                {arrow} {abs(change):.1f}%
            </div>
            """

        else:

            change_html = f"""
            <div style="
                margin-top:8px;
                font-size:14px;
                color:#22C55E;
                font-weight:600;
            ">
                {change}
            </div>
            """

    subtitle_html = ""

    if subtitle:

        subtitle_html = f"""
        <div style="
            color:#94A3B8;
            font-size:13px;
            margin-top:8px;
        ">
            {subtitle}
        </div>
        """

    st.markdown(
        f"""
<div style="
background:linear-gradient(135deg,#1E293B,#111827);
padding:22px;
border-radius:18px;
border:1px solid rgba(255,255,255,.08);
box-shadow:0 8px 24px rgba(0,0,0,.30);
transition:.3s;
min-height:185px;
">

<div style="
display:flex;
justify-content:space-between;
align-items:flex-start;
">

<div>

<div style="
font-size:14px;
color:#94A3B8;
font-weight:600;
letter-spacing:.4px;
">

{title}

</div>

<div style="
font-size:36px;
font-weight:800;
color:white;
margin-top:10px;
">

{value}

</div>

{subtitle_html}

{change_html}

<div style="
margin-top:14px;
font-size:12px;
color:#64748B;
">

Updated Live

</div>

</div>

<div style="
width:65px;
height:65px;
border-radius:16px;
background:rgba(255,255,255,.08);
display:flex;
justify-content:center;
align-items:center;
font-size:34px;
">

{icon}

</div>

</div>

</div>
""",
        unsafe_allow_html=True,
    )


# =====================================================
# SECTION HEADER
# =====================================================

def section_header(title, subtitle=""):

    st.markdown(
        f"""
<h2 style="
color:white;
margin-bottom:5px;
">

{title}

</h2>

<p style="
color:#94A3B8;
margin-top:0;
">

{subtitle}

</p>
""",
        unsafe_allow_html=True,
    )


# =====================================================
# CHART CONTAINER
# =====================================================

def chart_container(title):

    st.markdown(
        f"""
<div style="
background:#1E293B;
padding:20px;
border-radius:16px;
border:1px solid rgba(255,255,255,.08);
margin-bottom:15px;
">

<h4 style="color:white;margin:0;">

{title}

</h4>

</div>
""",
        unsafe_allow_html=True,
    )


# =====================================================
# AI SUMMARY CARD
# =====================================================

def ai_summary_card(summary):

    st.markdown(
        f"""
<div style="
background:linear-gradient(135deg,#0F172A,#1E293B);
padding:28px;
border-radius:20px;
border-left:6px solid #3B82F6;
box-shadow:0 10px 25px rgba(0,0,0,.35);
">

<h2 style="
color:white;
margin-top:0;
">

🤖 AI Executive Summary

</h2>

<div style="
font-size:15px;
line-height:1.9;
color:#E2E8F0;
">

{summary}

</div>

</div>
""",
        unsafe_allow_html=True,
    )