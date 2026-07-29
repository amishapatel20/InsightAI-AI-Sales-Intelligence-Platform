from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.data_loader import DataLoader
from backend.services.analytics_service import AnalyticsService
from backend.services.ai_service import AIService

# =====================================================
# FASTAPI APP
# =====================================================

app = FastAPI(
    title="InsightAI API",
    description="AI Sales Intelligence Platform",
    version="2.0.0",
)

# =====================================================
# CORS
# =====================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # Change in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =====================================================
# LOAD DATASET
# =====================================================

loader = DataLoader("data/train.csv")
loader.load_data()
loader.preprocess_data()

df = loader.get_dataframe()

analytics_service = AnalyticsService(df)
ai_service = AIService(df)

# =====================================================
# REQUEST MODELS
# =====================================================

class ChatRequest(BaseModel):
    question: str
    year: str = "All"
    region: str = "All"
    category: str = "All"
    segment: str = "All"


class ChartExplanationRequest(BaseModel):
    chart_name: str
    chart_data: list


# =====================================================
# HOME
# =====================================================

@app.get("/")
def home():
    return {
        "message": "InsightAI Backend Running 🚀"
    }


# =====================================================
# FILTER OPTIONS
# =====================================================

@app.get("/years")
def years():
    return analytics_service.get_years()


@app.get("/regions")
def regions():
    return analytics_service.get_regions()


@app.get("/categories")
def categories():
    return analytics_service.get_categories()


@app.get("/segments")
def segments():
    return analytics_service.get_segments()


# =====================================================
# KPI SUMMARY
# =====================================================

@app.get("/summary")
def summary(
    year: str = "All",
    region: str = "All",
    category: str = "All",
    segment: str = "All",
):
    return analytics_service.get_summary(
        year,
        region,
        category,
        segment,
    )


# =====================================================
# MONTHLY SALES
# =====================================================

@app.get("/monthly-sales")
def monthly_sales(
    year: str = "All",
    region: str = "All",
    category: str = "All",
    segment: str = "All",
):
    return analytics_service.get_monthly_sales(
        year,
        region,
        category,
        segment,
    )


# =====================================================
# REGION SALES
# =====================================================

@app.get("/region-sales")
def region_sales(
    year: str = "All",
    region: str = "All",
    category: str = "All",
    segment: str = "All",
):
    return analytics_service.get_region_sales(
        year,
        region,
        category,
        segment,
    )


# =====================================================
# CATEGORY SALES
# =====================================================

@app.get("/category-sales")
def category_sales(
    year: str = "All",
    region: str = "All",
    category: str = "All",
    segment: str = "All",
):
    return analytics_service.get_category_sales(
        year,
        region,
        category,
        segment,
    )


# =====================================================
# TOP PRODUCTS
# =====================================================

@app.get("/top-products")
def top_products(
    year: str = "All",
    region: str = "All",
    category: str = "All",
    segment: str = "All",
):
    return analytics_service.get_top_products(
        year,
        region,
        category,
        segment,
    )


# =====================================================
# AI DASHBOARD SUMMARY
# =====================================================

@app.get("/ai/dashboard-summary")
def dashboard_summary(
    year: str = "All",
    region: str = "All",
    category: str = "All",
    segment: str = "All",
):
    try:

        summary = ai_service.get_dashboard_summary(
            year,
            region,
            category,
            segment,
        )

        return {
            "success": True,
            "message": "Dashboard summary generated successfully.",
            "data": summary,
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e),
        )


# =====================================================
# AI CHAT
# =====================================================

@app.post("/ai/chat")
def ai_chat(request: ChatRequest):

    try:

        answer = ai_service.ask_question(
            question=request.question,
            year=request.year,
            region=request.region,
            category=request.category,
            segment=request.segment,
        )

        return {
            "success": True,
            "message": "AI response generated successfully.",
            "data": answer,
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e),
        )


# =====================================================
# AI CHART EXPLANATION
# =====================================================

@app.post("/ai/explain-chart")
def explain_chart(request: ChartExplanationRequest):

    try:

        explanation = ai_service.explain_chart(
            request.chart_name,
            request.chart_data,
        )

        return {
            "success": True,
            "message": "Chart explanation generated successfully.",
            "data": explanation,
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e),
        )


# =====================================================
# AI EXECUTIVE REPORT
# =====================================================

@app.get("/ai/report")
def executive_report(
    year: str = "All",
    region: str = "All",
    category: str = "All",
    segment: str = "All",
):

    try:

        report = ai_service.generate_report(
            year,
            region,
            category,
            segment,
        )

        return {
            "success": True,
            "message": "Executive report generated successfully.",
            "data": report,
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e),
        )