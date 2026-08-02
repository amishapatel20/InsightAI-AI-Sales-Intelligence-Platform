import pandas as pd
import streamlit as st

from components.cards import executive_hero, section_header
from components.charts import bar_chart, horizontal_bar_chart, line_chart
from components.filters import render_filters
from services.api_client import (
    get_category_sales,
    get_monthly_sales,
    get_region_sales,
    get_top_products,
)


def show_analytics():
    executive_hero(
        "Commercial intelligence",
        "Revenue Performance",
        "Investigate demand signals, commercial mix, regional concentration, and portfolio winners.",
    )
    filters = render_filters()

    monthly = pd.DataFrame(get_monthly_sales(**filters) or [])
    regions = pd.DataFrame(get_region_sales(**filters) or [])
    categories = pd.DataFrame(get_category_sales(**filters) or [])
    products = pd.DataFrame(get_top_products(**filters) or [])

    if monthly.empty:
        st.info("No records match the current filters.")
        return

    section_header("Revenue dynamics", "Compare momentum and market contribution.")
    left, right = st.columns(2)
    with left:
        st.plotly_chart(
            line_chart(monthly, "Month", "Sales", "Monthly Revenue"),
            use_container_width=True,
        )
    with right:
        st.plotly_chart(
            horizontal_bar_chart(regions, "Sales", "Region", "Revenue by Region"),
            use_container_width=True,
        )

    section_header("Portfolio performance", "Identify the product and category mix behind growth.")
    left, right = st.columns(2)
    with left:
        st.plotly_chart(
            bar_chart(categories, "Category", "Sales", "Revenue by Category"),
            use_container_width=True,
        )
    with right:
        st.subheader("Top products")
        st.dataframe(products, use_container_width=True, hide_index=True, height=430)

    st.download_button(
        "Download top products CSV",
        products.to_csv(index=False).encode("utf-8"),
        file_name="insightai_top_products.csv",
        mime="text/csv",
        use_container_width=True,
    )
