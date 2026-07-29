from backend.ai_engine import AIEngine
from backend.analytics import SalesAnalytics
from backend.services.analytics_service import AnalyticsService


class AIService:
    """
    Service layer for AI-powered business insights.

    Responsibilities:
    - Retrieve filtered business data
    - Prepare business context
    - Invoke the AI engine
    """

    def __init__(self, dataframe):
        self.analytics_service = AnalyticsService(dataframe)
        self.ai_engine = AIEngine()

    # =====================================================
    # DASHBOARD SUMMARY
    # =====================================================

    def get_dashboard_summary(
        self,
        year="All",
        region="All",
        category="All",
        segment="All",
    ):
        """
        Generate AI dashboard summary for the selected filters.
        """

        analytics = self._get_analytics(
            year,
            region,
            category,
            segment,
        )

        summary = {
            "total_sales": analytics.total_sales(),
            "total_orders": analytics.total_orders(),
            "total_customers": analytics.total_customers(),
            "total_products": analytics.total_products(),
        }

        region_df = (
            analytics.sales_by_region()
            .reset_index(name="Sales")
        )

        category_df = (
            analytics.sales_by_category()
            .reset_index(name="Sales")
        )

        product_df = (
            analytics.top_products(1)
            .reset_index(name="Sales")
        )

        top_region = region_df.iloc[0].to_dict()
        lowest_region = region_df.iloc[-1].to_dict()

        top_category = category_df.iloc[0].to_dict()
        lowest_category = category_df.iloc[-1].to_dict()

        top_product = product_df.iloc[0].to_dict()

        return self.ai_engine.generate_dashboard_summary(
            summary=summary,
            top_region=top_region,
            lowest_region=lowest_region,
            top_category=top_category,
            lowest_category=lowest_category,
            top_product=top_product,
        )

    # =====================================================
    # BUSINESS CHAT
    # =====================================================

    def ask_question(
        self,
        question,
        year="All",
        region="All",
        category="All",
        segment="All",
    ):
        """
        Ask AI questions about the filtered business data.
        """

        business_context = self._build_business_context(
            year,
            region,
            category,
            segment,
        )

        return self.ai_engine.answer_question(
            question=question,
            business_context=business_context,
        )

    # =====================================================
    # EXECUTIVE REPORT
    # =====================================================

    def generate_report(
        self,
        year="All",
        region="All",
        category="All",
        segment="All",
    ):
        """
        Generate an executive business report.
        """

        business_context = self._build_business_context(
            year,
            region,
            category,
            segment,
        )

        return self.ai_engine.generate_report(
            business_context
        )

    # =====================================================
    # CHART EXPLANATION
    # =====================================================

    def explain_chart(
        self,
        chart_name,
        chart_data,
    ):
        """
        Generate AI explanation for a chart.
        """

        return self.ai_engine.explain_chart(
            chart_name,
            chart_data,
        )

    # =====================================================
    # PRIVATE METHODS
    # =====================================================

    def _get_analytics(
        self,
        year="All",
        region="All",
        category="All",
        segment="All",
    ):
        """
        Returns a SalesAnalytics object
        using the filtered dataframe.
        """

        df = self.analytics_service.get_dataframe(
            year,
            region,
            category,
            segment,
        )

        return SalesAnalytics(df)

    def _build_business_context(
        self,
        year="All",
        region="All",
        category="All",
        segment="All",
    ):
        """
        Builds structured business context
        for AI prompts.
        """

        analytics = self._get_analytics(
            year,
            region,
            category,
            segment,
        )

        summary = {
            "Revenue": analytics.total_sales(),
            "Orders": analytics.total_orders(),
            "Customers": analytics.total_customers(),
            "Products": analytics.total_products(),
        }

        top_regions = (
            analytics.sales_by_region()
            .head(5)
            .to_dict()
        )

        top_categories = (
            analytics.sales_by_category()
            .head(5)
            .to_dict()
        )

        top_products = (
            analytics.top_products(10)
            .to_dict()
        )

        return f"""
Business Overview

Revenue:
{summary['Revenue']}

Orders:
{summary['Orders']}

Customers:
{summary['Customers']}

Products:
{summary['Products']}

Top Regions

{top_regions}

Top Categories

{top_categories}

Top Products

{top_products}
"""