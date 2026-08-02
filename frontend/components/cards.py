from html import escape

import streamlit as st


def format_number(value):
    """Format a numeric KPI for executive-level scanning."""
    try:
        numeric_value = float(value)
    except (TypeError, ValueError):
        return str(value)

    if numeric_value >= 1_000_000_000:
        return f"{numeric_value / 1_000_000_000:.2f}B"
    if numeric_value >= 1_000_000:
        return f"{numeric_value / 1_000_000:.2f}M"
    if numeric_value >= 1_000:
        return f"{numeric_value / 1_000:.1f}K"
    return f"{numeric_value:,.0f}"


def format_currency(value):
    """Format a monetary KPI for executive-level scanning."""
    try:
        numeric_value = float(value)
    except (TypeError, ValueError):
        return str(value)

    if numeric_value >= 1_000_000:
        return f"${numeric_value / 1_000_000:.2f}M"
    if numeric_value >= 1_000:
        return f"${numeric_value / 1_000:.1f}K"
    return f"${numeric_value:,.0f}"


def executive_hero(eyebrow, title, description):
    """Render the page-level leadership context."""
    st.markdown(
        (
            '<section class="executive-hero">'
            f'<p class="eyebrow">{escape(eyebrow)}</p>'
            f"<h1>{escape(title)}</h1>"
            f"<p>{escape(description)}</p>"
            "</section>"
        ),
        unsafe_allow_html=True,
    )


def metric_card(title, value, icon, currency=False, subtitle="", status="Live"):
    """Render a compact, safe KPI card without markdown parsing nested HTML."""
    formatted_value = format_currency(value) if currency else format_number(value)
    st.markdown(
        (
            '<article class="metric-card">'
            '<div class="metric-card__top">'
            f'<span class="metric-card__label">{escape(title)}</span>'
            f'<span class="metric-card__icon">{escape(icon)}</span>'
            "</div>"
            f'<p class="metric-card__value">{escape(formatted_value)}</p>'
            f'<p class="metric-card__subtitle">{escape(subtitle)}</p>'
            f'<span class="metric-card__status"><span></span>{escape(status)}</span>'
            "</article>"
        ),
        unsafe_allow_html=True,
    )


def insight_card(label, title, detail, accent="blue"):
    """Render a concise action-oriented decision card."""
    st.markdown(
        (
            f'<article class="insight-card insight-card--{escape(accent)}">'
            f'<p>{escape(label)}</p>'
            f"<h3>{escape(title)}</h3>"
            f"<span>{escape(detail)}</span>"
            "</article>"
        ),
        unsafe_allow_html=True,
    )


def section_header(title, subtitle):
    st.markdown(
        (
            '<div class="section-heading">'
            f"<h2>{escape(title)}</h2>"
            f"<p>{escape(subtitle)}</p>"
            "</div>"
        ),
        unsafe_allow_html=True,
    )
