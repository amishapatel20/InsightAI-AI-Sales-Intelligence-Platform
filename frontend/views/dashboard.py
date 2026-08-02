import pandas as pd
import streamlit as st

from components.cards import executive_hero, insight_card, metric_card, section_header
from components.charts import donut_chart, horizontal_bar_chart, line_chart
from components.filters import render_filters
from services.api_client import (
    get_category_sales,
    get_monthly_sales,
    get_region_sales,
    get_summary,
    get_top_products,
)


def _dataframe(data):
    return pd.DataFrame(data) if data else pd.DataFrame()


def show_dashboard():
    executive_hero(
        "Leadership workspace",
        "Executive Overview",
        "A decision-ready view of commercial health, growth concentration, and next actions.",
    )
    filters = render_filters()

    summary = get_summary(**filters)
    if summary is None:
        st.error("Executive data is unavailable. Confirm the API is running.")
        return

    monthly_df = _dataframe(get_monthly_sales(**filters))
    region_df = _dataframe(get_region_sales(**filters))
    category_df = _dataframe(get_category_sales(**filters))
    product_df = _dataframe(get_top_products(**filters))

    section_header(
        "Commercial health",
        "Core business indicators for the selected organizational scope.",
    )
    revenue, orders, customers, products = st.columns(4)
    with revenue:
        metric_card("Revenue", summary["total_sales"], "↗", True, "Sales captured")
    with orders:
        metric_card("Orders", summary["total_orders"], "□", False, "Orders processed")
    with customers:
        metric_card("Customers", summary["total_customers"], "◎", False, "Active buyers")
    with products:
        metric_card("Products", summary["total_products"], "◇", False, "Portfolio reach")

    if region_df.empty or category_df.empty or product_df.empty:
        st.info("There is not enough data in this scope to generate leadership signals.")
        return

    top_region = region_df.iloc[0]
    lowest_region = region_df.iloc[-1]
    top_category = category_df.iloc[0]
    top_product = product_df.iloc[0]
    region_share = top_region["Sales"] / region_df["Sales"].sum() * 100

    section_header(
        "Executive signals",
        "The most important commercial opportunities and risks right now.",
    )
    signal_one, signal_two, signal_three = st.columns(3)
    with signal_one:
        insight_card(
            "Growth engine",
            f"{top_region['Region']} leads the portfolio",
            f"${top_region['Sales']:,.0f} in sales, representing {region_share:.1f}% of regional revenue.",
            "green",
        )
    with signal_two:
        insight_card(
            "Portfolio winner",
            str(top_category["Category"]),
            f"Highest category contribution at ${top_category['Sales']:,.0f}.",
            "blue",
        )
    with signal_three:
        insight_card(
            "Attention required",
            f"{lowest_region['Region']} market",
            f"Lowest regional sales at ${lowest_region['Sales']:,.0f}; review coverage and demand drivers.",
            "amber",
        )

    section_header(
        "Performance pulse",
        "Revenue momentum and geographic concentration across the selected scope.",
    )
    trend_column, region_column = st.columns([1.7, 1])
    with trend_column:
        if not monthly_df.empty:
            st.plotly_chart(
                line_chart(monthly_df, "Month", "Sales", "Revenue momentum"),
                use_container_width=True,
            )
    with region_column:
        st.plotly_chart(
            horizontal_bar_chart(region_df, "Sales", "Region", "Regional contribution"),
            use_container_width=True,
        )

    portfolio_column, product_column = st.columns([1, 1.25])
    with portfolio_column:
        st.plotly_chart(
            donut_chart(category_df, "Category", "Sales", "Portfolio mix"),
            use_container_width=True,
        )
    with product_column:
        section_header("Priority products", "Products with the strongest commercial pull.")
        display_products = product_df.copy()
        display_products["Sales"] = display_products["Sales"].map("${:,.0f}".format)
        st.dataframe(
            display_products,
            use_container_width=True,
            hide_index=True,
            height=390,
        )

    with st.expander("Leadership briefing", expanded=False):
        st.markdown(
            f"""
**Protect the growth engine:** {top_region["Region"]} is the leading region. Maintain
availability for **{top_product["Product Name"]}**, the top product by sales.

**Scale what works:** Extend the commercial playbook behind **{top_category["Category"]}**
to adjacent accounts and markets.

**Intervene deliberately:** Review coverage, pricing, and demand barriers in
**{lowest_region["Region"]}** before committing incremental spend.
"""
        )
