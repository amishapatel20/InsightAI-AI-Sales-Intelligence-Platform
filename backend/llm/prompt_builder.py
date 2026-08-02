from typing import Dict, List


class PromptBuilder:
    """
    Builds structured prompts for Gemini AI.
    """

    @staticmethod
    def dashboard_summary(
        summary: Dict,
        top_region: Dict,
        lowest_region: Dict,
        top_category: Dict,
        lowest_category: Dict,
        top_product: Dict,
    ) -> str:

        return f"""
You are a Senior Business Consultant and Data Analyst.

Your task is to analyze the business performance and provide
consulting-quality insights.

========================
BUSINESS METRICS
========================

Revenue:
${summary["total_sales"]:,.2f}

Orders:
{summary["total_orders"]}

Customers:
{summary["total_customers"]}

Products:
{summary["total_products"]}

========================
TOP PERFORMERS
========================

Top Region:
{top_region["Region"]}

Sales:
${top_region["Sales"]:,.2f}

Top Category:
{top_category["Category"]}

Sales:
${top_category["Sales"]:,.2f}

Top Product:
{top_product["Product Name"]}

Sales:
${top_product["Sales"]:,.2f}

========================
LOWEST PERFORMERS
========================

Lowest Region:
{lowest_region["Region"]}

Sales:
${lowest_region["Sales"]:,.2f}

Lowest Category:
{lowest_category["Category"]}

Sales:
${lowest_category["Sales"]:,.2f}

========================
YOUR TASK
========================

Generate a professional business report.

Structure:

1. Executive Summary

2. Business Health
(Good / Moderate / Poor)

3. Key Insights
(3-5 bullet points)

4. Business Risks

5. Actionable Recommendations

6. Next Best Action

Keep the tone concise, professional,
and suitable for senior executives.

Do NOT repeat raw numbers unnecessarily.
Explain what they mean.
"""

    @staticmethod
    def chart_explanation(
        chart_name: str,
        chart_data: List[Dict],
    ) -> str:

        return f"""
You are a senior business analyst.

Explain the following chart.

Chart:

{chart_name}

Data:

{chart_data}

Provide

1. What the chart shows

2. Interesting observations

3. Possible reasons

4. Business impact

5. Recommendation
"""

    @staticmethod
    def answer_question(
        question: str,
        business_context: str,
    ) -> str:

        return f"""
You are an AI Business Copilot.

Business Context

{business_context}

User Question

{question}

Answer professionally using only the retrieved evidence and business context.

When making factual claims, cite the relevant source ID in square brackets.

For a question about which region needs attention, use the lowest sales region
explicitly named in [region-comparison] when that source is available. Explain
that this is a sales-based priority, not a conclusion about targets,
profitability, or growth, unless those metrics are present in the evidence.

If information is insufficient,
state that clearly instead of making assumptions.
"""

    @staticmethod
    def executive_report(
        business_context: str,
    ) -> str:

        return f"""
Generate a consulting-style executive report.

Business Context

{business_context}

Include

Executive Summary

Business Performance

Strengths

Weaknesses

Risks

Recommendations

Future Opportunities

Action Plan

Keep the report under 500 words.
"""