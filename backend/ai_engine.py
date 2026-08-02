from backend.llm.gemini_client import GeminiClient
from backend.llm.prompt_builder import PromptBuilder


class AIEngine:
    """
    Core AI Engine responsible for generating
    business insights using Gemini.
    """

    def __init__(self):
        self.client = None

    def _client(self):
        """Delay API-key validation until an AI operation is requested."""
        if self.client is None:
            self.client = GeminiClient()
        return self.client

    # =====================================================
    # DASHBOARD SUMMARY
    # =====================================================

    def generate_dashboard_summary(
        self,
        summary,
        top_region,
        lowest_region,
        top_category,
        lowest_category,
        top_product,
    ):
        """
        Generate AI dashboard summary.
        """

        prompt = PromptBuilder.dashboard_summary(
            summary=summary,
            top_region=top_region,
            lowest_region=lowest_region,
            top_category=top_category,
            lowest_category=lowest_category,
            top_product=top_product,
        )

        return self._client().generate(prompt)

    # =====================================================
    # BUSINESS CHAT
    # =====================================================

    def answer_question(
        self,
        question,
        business_context,
    ):
        """
        Answer business questions.
        """

        prompt = PromptBuilder.answer_question(
            question=question,
            business_context=business_context,
        )

        return self._client().generate(prompt)

    # =====================================================
    # CHART EXPLANATION
    # =====================================================

    def explain_chart(
        self,
        chart_name,
        chart_data,
    ):
        """
        Explain dashboard chart.
        """

        prompt = PromptBuilder.chart_explanation(
            chart_name=chart_name,
            chart_data=chart_data,
        )

        return self._client().generate(prompt)

    # =====================================================
    # EXECUTIVE REPORT
    # =====================================================

    def generate_report(
        self,
        business_context,
    ):
        """
        Generate executive report.
        """

        prompt = PromptBuilder.executive_report(
            business_context=business_context,
        )

        return self._client().generate(prompt)