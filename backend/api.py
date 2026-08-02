from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from backend.config import CORS_ORIGINS, DATASET_PATH, GEMINI_API_KEY
from backend.data_loader import DataLoader
from backend.models.api_models import ChartExplanationRequest, ChatRequest
from backend.services.ai_service import AIService
from backend.services.analytics_service import AnalyticsService


@asynccontextmanager
async def lifespan(app: FastAPI):
    if not DATASET_PATH.is_file():
        raise RuntimeError(f"Sales dataset was not found: {DATASET_PATH}")

    loader = DataLoader(DATASET_PATH)
    loader.load_data()
    loader.preprocess_data()
    dataframe = loader.get_dataframe()

    app.state.analytics_service = AnalyticsService(dataframe)
    app.state.ai_service = AIService(dataframe)
    app.state.record_count = len(dataframe)
    yield


app = FastAPI(
    title="InsightAI API",
    description="Grounded AI sales intelligence APIs.",
    version="2.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


@app.exception_handler(ValueError)
async def invalid_request_error(_: Request, error: ValueError):
    return JSONResponse(status_code=400, content={"detail": str(error)})


def analytics_service(request: Request) -> AnalyticsService:
    return request.app.state.analytics_service


def ai_service(request: Request) -> AIService:
    return request.app.state.ai_service


def raise_ai_error(error: RuntimeError | ValueError) -> None:
    raise HTTPException(
        status_code=503,
        detail="The AI provider is unavailable. Configure GEMINI_API_KEY and try again.",
    ) from error


@app.get("/")
def home():
    return {"message": "InsightAI API is running.", "version": app.version}


@app.get("/health")
def health(request: Request):
    return {
        "status": "healthy",
        "dataset_records": request.app.state.record_count,
        "ai_provider_configured": bool(GEMINI_API_KEY),
    }


@app.get("/years")
def years(request: Request):
    return analytics_service(request).get_years()


@app.get("/regions")
def regions(request: Request):
    return analytics_service(request).get_regions()


@app.get("/categories")
def categories(request: Request):
    return analytics_service(request).get_categories()


@app.get("/segments")
def segments(request: Request):
    return analytics_service(request).get_segments()


@app.get("/summary")
def summary(request: Request, year: str = "All", region: str = "All",
            category: str = "All", segment: str = "All"):
    return analytics_service(request).get_summary(year, region, category, segment)


@app.get("/monthly-sales")
def monthly_sales(request: Request, year: str = "All", region: str = "All",
                  category: str = "All", segment: str = "All"):
    return analytics_service(request).get_monthly_sales(year, region, category, segment)


@app.get("/region-sales")
def region_sales(request: Request, year: str = "All", region: str = "All",
                 category: str = "All", segment: str = "All"):
    return analytics_service(request).get_region_sales(year, region, category, segment)


@app.get("/category-sales")
def category_sales(request: Request, year: str = "All", region: str = "All",
                   category: str = "All", segment: str = "All"):
    return analytics_service(request).get_category_sales(year, region, category, segment)


@app.get("/top-products")
def top_products(request: Request, year: str = "All", region: str = "All",
                 category: str = "All", segment: str = "All"):
    return analytics_service(request).get_top_products(year, region, category, segment)


@app.post("/ai/chat")
def ai_chat(request: Request, payload: ChatRequest):
    try:
        answer, sources = ai_service(request).ask_question_with_sources(
            question=payload.question,
            year=payload.year,
            region=payload.region,
            category=payload.category,
            segment=payload.segment,
        )
    except (RuntimeError, ValueError) as error:
        raise_ai_error(error)

    return {
        "success": True,
        "message": "Grounded AI response generated.",
        "data": answer,
        "sources": sources,
    }


@app.post("/ai/explain-chart")
def explain_chart(request: Request, payload: ChartExplanationRequest):
    try:
        explanation = ai_service(request).explain_chart(
            payload.chart_name,
            payload.chart_data,
        )
    except (RuntimeError, ValueError) as error:
        raise_ai_error(error)
    return {"success": True, "message": "Chart explanation generated.", "data": explanation}


@app.get("/ai/report")
def executive_report(request: Request, year: str = "All", region: str = "All",
                     category: str = "All", segment: str = "All"):
    try:
        report = ai_service(request).generate_report(year, region, category, segment)
    except (RuntimeError, ValueError) as error:
        raise_ai_error(error)
    return {"success": True, "message": "Executive report generated.", "data": report}
