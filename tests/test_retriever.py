import pandas as pd

from backend.rag.retriever import SalesKnowledgeBase
from backend.services.ai_service import AIService


def test_retriever_returns_ranked_product_evidence():
    dataframe = pd.DataFrame(
        {
            "Sales": [50.0, 250.0],
            "Order ID": ["A-1", "B-1"],
            "Customer ID": ["C-1", "C-2"],
            "Product ID": ["P-1", "P-2"],
            "Region": ["East", "West"],
            "Category": ["Office Supplies", "Technology"],
            "Segment": ["Consumer", "Corporate"],
            "Product Name": ["Paper", "Laptop"],
        }
    )

    sources = SalesKnowledgeBase(dataframe).retrieve("Which laptop product sells best?")

    assert sources[0].source_id == "product-Laptop"
    assert "generated $250.00" in sources[0].content


def test_retriever_rejects_empty_questions():
    dataframe = pd.DataFrame(
        columns=[
            "Sales", "Order ID", "Customer ID", "Product ID", "Region",
            "Category", "Segment", "Product Name",
        ]
    )

    try:
        SalesKnowledgeBase(dataframe).retrieve(" ")
    except ValueError as error:
        assert str(error) == "A question is required for retrieval."
    else:
        raise AssertionError("Expected retrieval to reject an empty question.")


def test_retriever_returns_regional_comparison_for_attention_questions():
    dataframe = pd.DataFrame(
        {
            "Sales": [500.0, 300.0, 100.0],
            "Order ID": ["A-1", "B-1", "C-1"],
            "Customer ID": ["C-1", "C-2", "C-3"],
            "Product ID": ["P-1", "P-2", "P-3"],
            "Region": ["West", "East", "South"],
            "Category": ["Furniture", "Technology", "Office Supplies"],
            "Segment": ["Consumer", "Corporate", "Home Office"],
            "Product Name": ["Chair", "Laptop", "Paper"],
        }
    )

    sources = SalesKnowledgeBase(dataframe).retrieve(
        "Which region needs attention and why?"
    )

    comparison = next(
        source for source in sources if source.source_id == "region-comparison"
    )
    assert "Lowest sales region: South at $100.00" in comparison.content


def test_ai_service_returns_deterministic_regional_attention_answer():
    dataframe = pd.DataFrame(
        {
            "Sales": [500.0, 300.0, 100.0],
            "Order ID": ["A-1", "B-1", "C-1"],
            "Customer ID": ["C-1", "C-2", "C-3"],
            "Product ID": ["P-1", "P-2", "P-3"],
            "Region": ["West", "East", "South"],
            "Category": ["Furniture", "Technology", "Office Supplies"],
            "Segment": ["Consumer", "Corporate", "Home Office"],
            "Product Name": ["Chair", "Laptop", "Paper"],
        }
    )

    answer, sources = AIService(dataframe).ask_question_with_sources(
        "Which region needs attention and why?"
    )

    assert "South needs the most attention" in answer
    assert "[region-comparison]" in answer
    assert any(source["id"] == "region-comparison" for source in sources)
