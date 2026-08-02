import pandas as pd
import streamlit as st

from components.cards import executive_hero, section_header
from components.filters import render_filters
from services.api_client import (
    get_ai_report,
    get_category_sales,
    get_region_sales,
    get_summary,
    get_top_products,
)


def _local_report(summary, regions, categories, products):
    top_region = regions.iloc[0]
    lowest_region = regions.iloc[-1]
    top_category = categories.iloc[0]
    top_product = products.iloc[0]
    return f"""# InsightAI Executive Sales Report

## Selected scope
Revenue: ${summary["total_sales"]:,.2f}
Orders: {summary["total_orders"]:,}
Customers: {summary["total_customers"]:,}

## Performance highlights
- **{top_region["Region"]}** is the leading region with ${top_region["Sales"]:,.2f} in sales.
- **{top_category["Category"]}** is the leading category with ${top_category["Sales"]:,.2f} in sales.
- **{top_product["Product Name"]}** is the top product with ${top_product["Sales"]:,.2f} in sales.

## Recommended actions
1. Replicate the operating approach from **{top_region["Region"]}** in lower-performing territories.
2. Protect availability and promotion of **{top_product["Product Name"]}**.
3. Investigate demand, pricing, and channel coverage in **{lowest_region["Region"]}**, the lowest-performing region.
"""


def show_reports():
    executive_hero(
        "Governance workspace",
        "Board Reporting",
        "Generate an evidence-based executive brief for leadership review and decision meetings.",
    )
    filters = render_filters()

    summary = get_summary(**filters)
    regions = pd.DataFrame(get_region_sales(**filters) or [])
    categories = pd.DataFrame(get_category_sales(**filters) or [])
    products = pd.DataFrame(get_top_products(**filters) or [])
    if summary is None or regions.empty or categories.empty or products.empty:
        st.info("No report is available for the current filters.")
        return

    local_report = _local_report(summary, regions, categories, products)
    section_header("Decision brief", "A shareable report generated from the active organizational scope.")
    st.markdown(local_report)
    st.download_button(
        "Download data report",
        local_report,
        file_name="insightai_executive_report.md",
        mime="text/markdown",
        use_container_width=True,
    )

    st.divider()
    section_header("AI board narrative", "Optional Gemini analysis for a more detailed strategic narrative.")
    st.caption("Uses Gemini to add narrative analysis to the same selected scope.")
    if st.button("Generate AI report", type="primary"):
        with st.spinner("Generating an executive narrative..."):
            response = get_ai_report(**filters)
        if response:
            st.session_state.ai_report = response["data"]

    if report := st.session_state.get("ai_report"):
        st.markdown(report)
        st.download_button(
            "Download AI report",
            report,
            file_name="insightai_ai_report.md",
            mime="text/markdown",
            use_container_width=True,
        )
