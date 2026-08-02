from backend.ai_engine import AIEngine
from backend.analytics import SalesAnalytics
from backend.services.analytics_service import AnalyticsService
from backend.rag.retriever import SalesKnowledgeBase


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

    def ask_question_with_sources(
        self,
        question,
        year="All",
        region="All",
        category="All",
        segment="All",
    ):
        """Answer a question using retrieved business evidence and return citations."""
        filtered_dataframe = self.analytics_service.get_dataframe(
            year,
            region,
            category,
            segment,
        )
        sources = SalesKnowledgeBase(filtered_dataframe).retrieve(question)
        regional_attention_answer = self._regional_attention_answer(
            question,
            filtered_dataframe,
        )
        if regional_attention_answer is not None:
            return regional_attention_answer, [
                source.to_api_dict() for source in sources
            ]

        evidence = "\n".join(
            f"[{source.source_id}] {source.content}" for source in sources
        )
        answer = self.ai_engine.answer_question(
            question=question,
            business_context=(
                f"{self._build_business_context(year, region, category, segment)}\n\n"
                f"Retrieved evidence:\n{evidence}"
            ),
        )
        return answer, [source.to_api_dict() for source in sources]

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

    @staticmethod
    def _regional_attention_answer(question, dataframe):
        """Return a factual priority when the question asks to compare regions."""
        normalized_question = question.lower()
        attention_terms = (
            "attention",
            "focus",
            "lowest",
            "weakest",
            "underperform",
            "priority",
        )
        if "region" not in normalized_question or not any(
            term in normalized_question for term in attention_terms
        ):
            return None

        regional_sales = dataframe.groupby("Region")["Sales"].sum().sort_values(
            ascending=False
        )
        if len(regional_sales) < 2:
            return None

        lowest_region = regional_sales.index[-1]
        lowest_sales = regional_sales.iloc[-1]
        highest_region = regional_sales.index[0]
        highest_sales = regional_sales.iloc[0]
        total_sales = regional_sales.sum()
        lowest_share = lowest_sales / total_sales * 100

        return (
            f"**{lowest_region} needs the most attention** based on regional sales. "
            f"It generated ${lowest_sales:,.2f}, the lowest result across "
            f"{len(regional_sales)} regions and {lowest_share:.1f}% of regional "
            f"revenue. {highest_region} led with ${highest_sales:,.2f}, so the "
            f"priority is to investigate coverage, demand, and product mix in "
            f"{lowest_region}. This is a sales-based priority only; targets, "
            f"profitability, and growth rates are not available in this dataset. "
            "[region-comparison]"
        )