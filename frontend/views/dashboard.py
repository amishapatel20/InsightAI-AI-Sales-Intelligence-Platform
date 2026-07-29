import pandas as pd
import streamlit as st

from components.filters import render_filters

from components.cards import (
    metric_card,
    ai_summary_card,
)

from components.charts import (
    line_chart,
    horizontal_bar_chart,
    donut_chart,
)

from services.api_client import (
    get_summary,
    get_monthly_sales,
    get_region_sales,
    get_category_sales,
    get_top_products,
)


def show_dashboard():

    # =====================================================
    # HEADER
    # =====================================================

    st.title("📊 InsightAI Dashboard")
    st.caption("AI Powered Sales Intelligence Platform")

    st.markdown("---")

    # =====================================================
    # FILTERS
    # =====================================================

    filters = render_filters()

    st.markdown("")

    # =====================================================
    # LOAD DATA
    # =====================================================

    summary = get_summary(**filters)

    if summary is None:

        st.error("Unable to load dashboard.")

        return

    monthly = get_monthly_sales(**filters)
    region = get_region_sales(**filters)
    category = get_category_sales(**filters)
    products = get_top_products(**filters)

    monthly_df = pd.DataFrame(monthly) if monthly else pd.DataFrame()
    region_df = pd.DataFrame(region) if region else pd.DataFrame()
    category_df = pd.DataFrame(category) if category else pd.DataFrame()
    product_df = pd.DataFrame(products) if products else pd.DataFrame()

    # =====================================================
    # KPI SECTION
    # =====================================================

    st.markdown("## 📌 Business Overview")

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        metric_card(
            title="Revenue",
            value=summary["total_sales"],
            icon="💰",
            currency=True,
            subtitle="Overall Sales"
        )

    with c2:

        metric_card(
            title="Orders",
            value=summary["total_orders"],
            icon="📦",
            subtitle="Orders Processed"
        )

    with c3:

        metric_card(
            title="Customers",
            value=summary["total_customers"],
            icon="👥",
            subtitle="Unique Customers"
        )

    with c4:

        metric_card(
            title="Products",
            value=summary["total_products"],
            icon="📈",
            subtitle="Products Sold"
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # =====================================================
    # CHARTS ROW 1
    # =====================================================

    left, right = st.columns([2, 1])

    with left:

        st.subheader("📈 Revenue Trend")

        if not monthly_df.empty:

            fig = line_chart(
                monthly_df,
                x="Month",
                y="Sales",
                title="Monthly Revenue Trend"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.info("No monthly sales available.")

    with right:

        st.subheader("🌍 Regional Sales")

        if not region_df.empty:

            fig = horizontal_bar_chart(
                region_df,
                x="Sales",
                y="Region",
                title="Revenue by Region"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.info("No regional sales available.")

    st.markdown("<br>", unsafe_allow_html=True)

        # =====================================================
    # CHARTS ROW 2
    # =====================================================

    left, right = st.columns([1, 1])

    # -----------------------------------------------------
    # CATEGORY DISTRIBUTION
    # -----------------------------------------------------

    with left:

        st.subheader("📦 Category Distribution")

        if not category_df.empty:

            fig = donut_chart(
                category_df,
                names="Category",
                values="Sales",
                title="Sales by Category"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.info("No category data available.")

    # -----------------------------------------------------
    # TOP PRODUCTS
    # -----------------------------------------------------

    with right:

        st.subheader("🏆 Top Products")

        if not product_df.empty:

            product_df = product_df.copy()

            medals = ["🥇", "🥈", "🥉"]

            ranks = []

            for i in range(len(product_df)):

                if i < 3:
                    ranks.append(medals[i])
                else:
                    ranks.append(str(i + 1))

            product_df.insert(
                0,
                "Rank",
                ranks
            )

            product_df["Sales"] = (
                product_df["Sales"]
                .astype(float)
                .round(2)
            )

            st.dataframe(
                product_df,
                use_container_width=True,
                hide_index=True,
                height=420
            )

        else:

            st.info("No product data available.")

    st.markdown("<br>", unsafe_allow_html=True)

    # =====================================================
    # BUSINESS INSIGHTS
    # =====================================================

    st.subheader("📌 Business Insights")

    if (
        not region_df.empty
        and
        not category_df.empty
        and
        not product_df.empty
    ):

        top_region = region_df.sort_values(
            "Sales",
            ascending=False
        ).iloc[0]

        lowest_region = region_df.sort_values(
            "Sales"
        ).iloc[0]

        top_category = category_df.sort_values(
            "Sales",
            ascending=False
        ).iloc[0]

        top_product = product_df.sort_values(
            "Sales",
            ascending=False
        ).iloc[0]

        c1, c2, c3, c4 = st.columns(4)

        with c1:

            st.metric(
                label="🏆 Best Region",
                value=top_region["Region"],
                delta=f"${top_region['Sales']:,.0f}"
            )

        with c2:

            st.metric(
                label="📦 Top Category",
                value=top_category["Category"],
                delta=f"${top_category['Sales']:,.0f}"
            )

        with c3:

            product_name = top_product["Product Name"]

            if len(product_name) > 25:
                product_name = product_name[:22] + "..."

            st.metric(
                label="⭐ Top Product",
                value=product_name,
                delta=f"${top_product['Sales']:,.0f}"
            )

        with c4:

            st.metric(
                label="📉 Lowest Region",
                value=lowest_region["Region"],
                delta=f"${lowest_region['Sales']:,.0f}"
            )

    st.markdown("---")


        # =====================================================
    # AI EXECUTIVE SUMMARY
    # =====================================================

    st.subheader("🤖 AI Executive Summary")

    if (
        not region_df.empty
        and
        not category_df.empty
        and
        not product_df.empty
    ):

        # -------------------------
        # Calculate Insights
        # -------------------------

        total_sales = float(summary["total_sales"])

        top_region = region_df.sort_values(
            "Sales",
            ascending=False
        ).iloc[0]

        lowest_region = region_df.sort_values(
            "Sales"
        ).iloc[0]

        top_category = category_df.sort_values(
            "Sales",
            ascending=False
        ).iloc[0]

        lowest_category = category_df.sort_values(
            "Sales"
        ).iloc[0]

        top_product = product_df.sort_values(
            "Sales",
            ascending=False
        ).iloc[0]

        region_share = (
            top_region["Sales"] /
            region_df["Sales"].sum()
        ) * 100

        category_share = (
            top_category["Sales"] /
            category_df["Sales"].sum()
        ) * 100

        summary_text = f"""
### 📊 Overall Business Performance

💰 **Revenue Generated**

${total_sales:,.0f}

📦 **Orders Processed**

{summary['total_orders']:,}

👥 **Customers Served**

{summary['total_customers']:,}

🛍 **Products Sold**

{summary['total_products']:,}

---

## 🚀 AI Insights

🏆 **{top_region['Region']}** is currently the highest-performing region,
contributing **{region_share:.1f}%** of the regional revenue.

📦 **{top_category['Category']}** leads all product categories,
contributing **{category_share:.1f}%** of category sales.

⭐ **{top_product['Product Name']}**
is the best-selling product in the selected filters.

📉 **{lowest_region['Region']}**
shows the weakest regional performance.

⚠ **{lowest_category['Category']}**
generates the lowest category revenue.

---

## 💡 AI Recommendations

✅ Continue investing in **{top_category['Category']}** inventory.

✅ Replicate the sales strategy used in **{top_region['Region']}**.

✅ Launch promotional campaigns for
**{lowest_region['Region']}**.

✅ Improve visibility of
**{lowest_category['Category']}** products.

✅ Maintain sufficient stock for
**{top_product['Product Name']}**.
"""

        ai_summary_card(summary_text)

    else:

        st.info("AI insights unavailable for the selected filters.")

    # =====================================================
    # FOOTER
    # =====================================================

    st.markdown("---")

    st.caption(
        "© 2026 InsightAI • AI Sales Intelligence Platform • Built with Streamlit, FastAPI & Plotly"
    )