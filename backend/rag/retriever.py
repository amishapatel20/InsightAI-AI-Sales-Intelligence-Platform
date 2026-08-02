"""Small, deterministic retrieval layer for sales intelligence evidence."""

from collections import Counter
from dataclasses import dataclass
import math
import re
from typing import Any

import pandas as pd


TOKEN_PATTERN = re.compile(r"[a-z0-9]+")


@dataclass(frozen=True)
class RetrievedDocument:
    """A source document returned by the business knowledge base."""

    source_id: str
    title: str
    content: str
    score: float

    def to_api_dict(self) -> dict[str, Any]:
        return {
            "id": self.source_id,
            "title": self.title,
            "content": self.content,
            "score": round(self.score, 4),
        }


class SalesKnowledgeBase:
    """Builds and searches concise, auditable sales facts from a dataframe."""

    def __init__(self, dataframe: pd.DataFrame):
        self.documents = self._build_documents(dataframe)
        self.document_frequencies = self._document_frequencies()

    def retrieve(self, question: str, limit: int = 5) -> list[RetrievedDocument]:
        """Return the highest-scoring evidence documents for a business question."""
        if not question or not question.strip():
            raise ValueError("A question is required for retrieval.")
        if limit < 1:
            raise ValueError("Retrieval limit must be at least one.")

        query_tokens = self._tokenize(question)
        if not query_tokens:
            return self.documents[:limit]

        scored_documents = [
            (self._score(query_tokens, document), document)
            for document in self.documents
        ]
        ranked = sorted(
            scored_documents,
            key=lambda item: (-item[0], item[1].source_id),
        )
        return [
            RetrievedDocument(
                source_id=document.source_id,
                title=document.title,
                content=document.content,
                score=score,
            )
            for score, document in ranked[:limit]
        ]

    def _build_documents(self, dataframe: pd.DataFrame) -> list[RetrievedDocument]:
        if dataframe.empty:
            return []

        documents = [
            RetrievedDocument(
                source_id="sales-overview",
                title="Filtered sales overview",
                content=(
                    f"Revenue: ${dataframe['Sales'].sum():,.2f}. "
                    f"Orders: {dataframe['Order ID'].nunique()}. "
                    f"Customers: {dataframe['Customer ID'].nunique()}. "
                    f"Products: {dataframe['Product ID'].nunique()}."
                ),
                score=0,
            )
        ]

        documents.extend(
            self._aggregate_documents(dataframe, "Region", "region", 20)
        )
        regional_comparison = self._regional_comparison_document(dataframe)
        if regional_comparison is not None:
            documents.append(regional_comparison)
        documents.extend(
            self._aggregate_documents(dataframe, "Category", "category", 20)
        )
        documents.extend(
            self._aggregate_documents(dataframe, "Segment", "segment", 20)
        )
        documents.extend(
            self._aggregate_documents(dataframe, "Product Name", "product", 50)
        )
        return documents

    @staticmethod
    def _aggregate_documents(
        dataframe: pd.DataFrame,
        column: str,
        kind: str,
        limit: int,
    ) -> list[RetrievedDocument]:
        totals = (
            dataframe.groupby(column)["Sales"]
            .sum()
            .sort_values(ascending=False)
            .head(limit)
        )
        return [
            RetrievedDocument(
                source_id=f"{kind}-{index}",
                title=f"{kind.title()}: {index}",
                content=f"{kind.title()} '{index}' generated ${sales:,.2f} in sales.",
                score=0,
            )
            for index, sales in totals.items()
        ]

    @staticmethod
    def _regional_comparison_document(
        dataframe: pd.DataFrame,
    ) -> RetrievedDocument | None:
        totals = dataframe.groupby("Region")["Sales"].sum().sort_values(ascending=False)
        if len(totals) < 2:
            return None

        ranked_regions = "; ".join(
            f"{region}: ${sales:,.2f}" for region, sales in totals.items()
        )
        lowest_region = totals.index[-1]
        lowest_sales = totals.iloc[-1]
        return RetrievedDocument(
            source_id="region-comparison",
            title="Regional sales comparison and attention priority",
            content=(
                f"Regional sales comparison, highest to lowest: {ranked_regions}. "
                f"Lowest sales region: {lowest_region} at ${lowest_sales:,.2f}. "
                "This identifies a sales-based attention priority only; targets, "
                "profitability, and growth rates are not available in this comparison."
            ),
            score=0,
        )

    def _document_frequencies(self) -> Counter:
        frequencies = Counter()
        for document in self.documents:
            frequencies.update(set(self._tokenize(f"{document.title} {document.content}")))
        return frequencies

    def _score(self, query_tokens: list[str], document: RetrievedDocument) -> float:
        document_tokens = Counter(
            self._tokenize(f"{document.title} {document.content}")
        )
        document_length = sum(document_tokens.values())
        if not document_length:
            return 0.0

        total_documents = max(len(self.documents), 1)
        return sum(
            (
                (1 + math.log(document_tokens[token]))
                * math.log((total_documents + 1) / (self.document_frequencies[token] + 1))
            )
            / math.sqrt(document_length)
            for token in set(query_tokens)
            if token in document_tokens
        )

    @staticmethod
    def _tokenize(text: str) -> list[str]:
        return TOKEN_PATTERN.findall(text.lower())
