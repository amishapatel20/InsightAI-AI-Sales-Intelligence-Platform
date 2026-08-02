# InsightAI: AI Sales Intelligence Platform

<img width="1920" height="1020" alt="InsightAI - Google Chrome 02-08-2026 11_18_51" src="https://github.com/user-attachments/assets/9775c180-30af-4377-8850-9c9d72c7e065" />
<img width="1920" height="1020" alt="InsightAI - Google Chrome 02-08-2026 11_18_39" src="https://github.com/user-attachments/assets/7f7aac6a-70b7-4927-aa9b-faf633a8b55a" />
<img width="1920" height="1020" alt="InsightAI - Google Chrome 02-08-2026 11_10_56" src="https://github.com/user-attachments/assets/c1c5acbe-6aee-4c55-9c98-0fef08ea76d1" />
<img width="1920" height="1020" alt="InsightAI - Google Chrome 02-08-2026 11_10_46" src="https://github.com/user-attachments/assets/af74b2dc-ea28-48a6-a85d-300c53c8cc24" />
<img width="1920" height="1020" alt="InsightAI - Google Chrome 02-08-2026 11_10_36" src="https://github.com/user-attachments/assets/4993e018-ff9c-416e-a822-7b9549c5c4e9" />
<img width="1920" height="1020" alt="InsightAI - Google Chrome 02-08-2026 11_10_26" src="https://github.com/user-attachments/assets/72a9240e-0b0a-446f-b11b-24d48ab0b4fa" />
<img width="1920" height="1020" alt="InsightAI - Google Chrome 02-08-2026 11_09_56" src="https://github.com/user-attachments/assets/d5d48802-ecc2-4b31-b647-4c5e7d1b0df2" />


> A production-minded sales intelligence application that combines business
> analytics, Retrieval-Augmented Generation (RAG), Gemini, Apache Spark, FastAPI,
> and a leadership-focused Streamlit workspace.

InsightAI turns a sales dataset into an organization-ready decision system. It
serves live KPIs and commercial analysis, produces a board-ready report, and
lets leaders ask natural-language questions that are grounded in retrieved sales
evidence and returned with citations.



## Why InsightAI Is Different

Many dashboard projects stop at charts, and many AI chatbot projects send
ungrounded questions directly to an LLM. InsightAI combines both disciplines:

1. **Grounded business AI**: before Gemini receives a question, the RAG layer
   retrieves ranked sales facts about regions, categories, segments, and
   products. The API returns those sources with the answer.
2. **Two execution scales**: pandas powers interactive local APIs while Apache
   Spark provides a bronze/silver/gold data-engineering pipeline for larger
   workloads.
3. **Organization-level workspaces**: the frontend is intentionally separated
   into Executive Overview, Commercial Performance, AI Strategy Studio, and
   Board Reporting rather than one overloaded dashboard.
4. **Operational API design**: configurable CORS, dataset validation at
   startup, health checks, input validation, and explicit AI-provider errors
   make the backend easier to operate than a notebook-only prototype.
5. **Evidence and exports**: reports and product data are downloadable; AI
   answers expose the retrieved evidence that informed them.

## Product Workspaces

| Workspace | Audience | Purpose |
|---|---|---|
| **Executive Overview** | Executives and sales leaders | Commercial health, KPI cards, growth signals, market risk, performance pulse, and leadership briefing. |
| **Commercial Performance** | Revenue operations and analysts | Revenue trends, regional contribution, category mix, product ranking, and CSV export. |
| **AI Strategy Studio** | Strategy and sales teams | Grounded natural-language business questions using active filters and cited sales evidence. |
| **Board Reporting** | Leadership and governance teams | Downloadable factual decision brief plus an optional Gemini board narrative. |

All workspaces share the same Year, Region, Category, and Segment filters, so
charts, reports, and AI responses use the same business scope.

## Architecture

```text
                         data/train.csv
                               |
                        DataLoader (pandas)
                               |
              +----------------+----------------+
              |                                 |
   FastAPI analytics services              Spark ETL job
              |                                 |
              v                                 v
      SalesAnalytics + APIs         bronze -> silver -> gold Parquet
              |
              +-------------------------+
              |                         |
              v                         v
     Streamlit organization UI       SalesKnowledgeBase (RAG)
                                        |
                                        v
                               Gemini via google-genai
                                        |
                                        v
                              cited AI answer / report
```

### Request Flow

1. A user chooses an organizational filter scope in Streamlit.
2. `frontend/services/api_client.py` calls the FastAPI endpoint.
3. `backend/api.py` delegates to `AnalyticsService` for filtered results.
4. For AI chat, `AIService` builds a `SalesKnowledgeBase` over the filtered
   dataset, retrieves top evidence, then supplies evidence plus business context
   to Gemini.
5. FastAPI returns the answer and its `sources`; the UI presents both.

## Technology Stack

| Area | Technology | Why It Is Used |
|---|---|---|
| Language | Python | One ecosystem for analytics, APIs, AI, and data engineering. |
| Interactive analytics | pandas and NumPy | Fast in-memory transformations for dashboard-sized data. |
| API | FastAPI and Uvicorn | Typed endpoints, OpenAPI documentation, lifecycle management, and efficient local serving. |
| UI | Streamlit | Fast delivery of a business-facing decision workspace. |
| Visualizations | Plotly | Interactive executive charts, tooltips, and export controls. |
| Generative AI | Google `google-genai` SDK | Supported Gemini client for answers and executive narratives. |
| RAG | Custom deterministic TF-IDF-style scorer | Transparent, dependency-light retrieval with source IDs and scores. |
| Data engineering | Apache Spark and Parquet | Scalable bronze/silver/gold processing and portable analytical data products. |
| Configuration | python-dotenv | Keeps keys and deployment-specific settings outside source control. |
| Testing | pandas-based retrieval tests | Validates evidence ranking and input rejection. |

## Repository Map

The table below explains every tracked source, configuration, data, asset, and
test file. Empty placeholder modules are listed honestly; they reserve
extension points but do not currently contain runtime logic.

```text
InsightAI-AI-Sales-Intelligence-Platform/
├── backend/                 # API, analytics, RAG, Gemini, and Spark logic
├── data/                    # Source sales data
├── frontend/                # Streamlit organization workspaces
├── tests/                   # Automated checks
├── README.md                # This guide
├── requirements.txt         # Python runtime dependencies
├── setup_project.py         # Original project scaffold utility
└── test.py                  # Command-line analytics demonstration
```

### Root Files

| File | Purpose | Connects To |
|---|---|---|
| `.gitignore` | Excludes virtual environments, `.env`, generated Spark lakehouse data, caches, and IDE files. | Protects secrets and generated artifacts from Git. |
| `README.md` | GitHub documentation, architecture guide, setup manual, and file map. | Describes the complete project. |
| `requirements.txt` | Declares pandas, Streamlit, FastAPI, Gemini, Spark, and related dependencies. | Installed into `.venv` with pip. |
| `setup_project.py` | Creates the initial project folder and empty-file layout. | Historical scaffolding helper; not required to run the current app. |
| `test.py` | Loads the dataset and prints KPI, ranking, trend, and Pareto analytics in a terminal. | Uses `DataLoader` and `SalesAnalytics`. |

### `backend/`: Application and Intelligence Layer

| File | Purpose | Connects To |
|---|---|---|
| `backend/__init__.py` | Marks `backend` as an importable Python package. | Enables imports such as `backend.api`. |
| `backend/config.py` | Loads `.env`, resolves project/data paths, reads Gemini settings, and parses allowed CORS origins. | Used by `api.py` and `llm/gemini_client.py`. |
| `backend/data_loader.py` | Loads CSV data, parses dates, fills postal codes, drops duplicates, and derives Year/Month/Quarter features. | Called by FastAPI startup and `test.py`. |
| `backend/analytics.py` | `SalesAnalytics` domain class for KPI, geography, category, product, trend, profitability, and Pareto calculations. | Used by analytics and AI services. |
| `backend/ai_engine.py` | Thin orchestration layer that creates prompts and invokes Gemini lazily. | Connects `AIService`, `PromptBuilder`, and `GeminiClient`. |
| `backend/api.py` | FastAPI application, lifespan dataset loading, CORS, health endpoint, validation/error handling, analytics routes, and AI routes. | Entry point for Uvicorn and all frontend API calls. |
| `backend/utils.py` | Reserved utility module; currently empty. | Extension point for shared backend helpers. |
| `backend/exceptions.py` | Reserved exception module; currently empty. | Extension point for domain-specific exception types. |

#### `backend/llm/`

| File | Purpose | Connects To |
|---|---|---|
| `backend/llm/gemini_client.py` | Supported `google-genai` client; submits generation requests to `gemini-flash-latest` by default. | Used lazily by `AIEngine`; reads `config.py`. |
| `backend/llm/prompt_builder.py` | Creates structured prompts for dashboard summaries, cited business questions, chart explanations, and executive reports. | Used by `AIEngine`; receives analytics/RAG context. |

#### `backend/models/`

| File | Purpose | Connects To |
|---|---|---|
| `backend/models/api_models.py` | Pydantic request/response models, including validated chat and chart-explanation payloads. | Used by FastAPI routes. |
| `backend/models/forecast_model.pkl` | Reserved serialized forecasting-model artifact. | Not wired into current endpoints; future forecasting extension point. |

#### `backend/services/`

| File | Purpose | Connects To |
|---|---|---|
| `backend/services/analytics_service.py` | Applies active filters, exposes dashboard-ready aggregates, validates year input, and returns filter options. | Wraps `SalesAnalytics`; called by API and AI service. |
| `backend/services/ai_service.py` | Builds filtered business context, invokes RAG, Gemini chat, chart explanation, and report generation. | Uses `AnalyticsService`, `SalesKnowledgeBase`, and `AIEngine`. |
| `backend/services/forecasting_service.py` | Reserved forecasting service module; currently empty. | Intended to load/use `forecast_model.pkl`. |
| `backend/services/report_service.py` | Reserved report service module; currently empty. | The current report flow is implemented through `AIService` and the frontend. |

#### `backend/rag/`

| File | Purpose | Connects To |
|---|---|---|
| `backend/rag/__init__.py` | Marks the RAG folder as a Python package. | Enables RAG imports. |
| `backend/rag/retriever.py` | Builds concise sales documents, scores them against a question, and returns ranked `RetrievedDocument` sources. | Called by `AIService.ask_question_with_sources`. |

The retriever creates evidence for:

- filtered sales overview;
- top regions;
- top categories;
- customer segments; and
- top products.

It uses tokenization, term frequency, inverse document frequency, and document
length normalization. This keeps retrieval deterministic and explainable without
requiring a separate vector database for the included dataset.

#### `backend/spark/`

| File | Purpose | Connects To |
|---|---|---|
| `backend/spark/__init__.py` | Marks Spark jobs as an importable package. | Enables `python -m backend.spark.sales_pipeline`. |
| `backend/spark/sales_pipeline.py` | Spark medallion ETL job: CSV ingestion, cleaning, Parquet persistence, and analytical gold aggregates. | Reads `data/train.csv`; writes `data/lakehouse/`. |

### `frontend/`: Organization Workspaces

| File | Purpose | Connects To |
|---|---|---|
| `frontend/__init__.py` | Marks frontend as a package. | Package support. |
| `frontend/app.py` | Streamlit entry point; loads CSS, renders navigation, and routes to each workspace. | Imports sidebar, navbar, and all views. |

#### `frontend/assets/`

| File | Purpose | Connects To |
|---|---|---|
| `frontend/assets/logo.png` | Logo asset available for branding extensions. | Not currently rendered by the shell. |
| `frontend/assets/style.css` | Dark executive visual system, KPI cards, leadership hero, workspace elements, and chat input styling. | Loaded by `frontend/app.py`. |

#### `frontend/components/`

| File | Purpose | Connects To |
|---|---|---|
| `frontend/components/__init__.py` | Marks the component directory as a package. | Package support. |
| `frontend/components/cards.py` | Safe HTML-based executive hero, KPI cards, insight cards, number formatting, and section headers. | Used by dashboard, analytics, reports, and AI pages. |
| `frontend/components/charts.py` | Shared Plotly theme and chart constructors for line, area, bar, horizontal bar, donut, pie, scatter, and empty charts. | Used by dashboard and analytics workspaces. |
| `frontend/components/filters.py` | Shared filter UI and persistent filter state; uses versioned widget keys for safe reset behavior. | Used by every workspace; calls API client metadata endpoints. |
| `frontend/components/sidebar.py` | Organization-level navigation shell. | Sets the `page` value consumed by `app.py`. |
| `frontend/components/navbar.py` | Date-aware workspace header. | Rendered by `app.py`. |
| `frontend/components/tables.py` | Reusable top-products dataframe helper. | Available for future table reuse. |
| `frontend/components/ai_chat.py` | Reserved AI chat component module; currently empty. | The active chat UI is in `views/ai_chat.py`. |
| `frontend/components/decision_cards.py` | Reserved decision-card component module; currently empty. | Future reusable decision-card extension point. |
| `frontend/components/footer.py` | Reserved footer component module; currently empty. | Footer is currently not separately rendered. |
| `frontend/components/quick_actions.py` | Reserved quick-actions component module; currently empty. | Future command/action extension point. |
| `frontend/components/report_card.py` | Reserved report-card component module; currently empty. | Future report presentation extension point. |

#### `frontend/services/` and `frontend/utils/`

| File | Purpose | Connects To |
|---|---|---|
| `frontend/services/__init__.py` | Marks frontend services as a package. | Package support. |
| `frontend/services/api_client.py` | Central HTTP client for filters, analytics data, AI chat, reports, cache refresh, and user-facing API errors. | Calls FastAPI at `http://127.0.0.1:8000`. |
| `frontend/utils/formatter.py` | Reserved formatter utility module; currently empty. | Formatting is currently handled in `components/cards.py`. |

#### `frontend/views/`

| File | Purpose | Connects To |
|---|---|---|
| `frontend/views/dashboard.py` | **Executive Overview**: leadership KPIs, decision signals, charts, priority products, and briefing. | Uses cards, charts, filters, and analytics API calls. |
| `frontend/views/analytics.py` | **Commercial Performance**: revenue dynamics, regional/category analysis, product table, and CSV export. | Uses charts, filters, and analytics API calls. |
| `frontend/views/ai_chat.py` | **AI Strategy Studio**: persistent grounded chat, shared filters, source display, and clear conversation control. | Calls `ask_ai`; displays RAG sources. |
| `frontend/views/reports.py` | **Board Reporting**: local factual executive report, Markdown downloads, and optional Gemini narrative. | Uses filters, analytics APIs, and `/ai/report`. |

### Data and Tests

| File | Purpose | Connects To |
|---|---|---|
| `data/train.csv` | Superstore-style sales dataset used by the dashboard, API, RAG layer, terminal script, and Spark ingestion. | Loaded by `DataLoader` and Spark. |
| `tests/__init__.py` | Marks the test folder as a package. | Test package support. |
| `tests/test_data_loader.py` | Placeholder test module. | Intended for `DataLoader` tests. |
| `tests/test_analytics.py` | Placeholder test module. | Intended for `SalesAnalytics` tests. |
| `tests/test_retriever.py` | Tests product evidence ranking and empty-question validation for the RAG retriever. | Validates `SalesKnowledgeBase`. |

### Generated Local Artifacts

These are deliberately ignored by Git:

| Path | How It Is Created | Purpose |
|---|---|---|
| `.venv/` | `python -m venv .venv` | Isolated local Python environment. |
| `.env` | Created locally from the environment template below. | Holds Gemini credentials and deployment settings. |
| `data/lakehouse/bronze/` | Spark pipeline | Raw Parquet ingestion layer. |
| `data/lakehouse/silver/` | Spark pipeline | Cleaned, deduplicated data partitioned by year. |
| `data/lakehouse/gold/` | Spark pipeline | Reusable monthly, regional, and product aggregates. |

## Data Engineering: Bronze, Silver, Gold

Run the Spark pipeline:

```powershell
.\.venv\Scripts\python.exe -m backend.spark.sales_pipeline `
  --input data\train.csv `
  --output data\lakehouse
```

| Layer | Output | Contents |
|---|---|---|
| Bronze | `bronze/sales` | Original CSV schema persisted to Parquet. |
| Silver | `silver/sales/Year=...` | Parsed dates, numeric sales, deduplication, non-null postal codes, and date dimensions. |
| Gold | `gold/monthly_sales` | Monthly sales and order metrics. |
| Gold | `gold/region_sales` | Regional sales, orders, and customers. |
| Gold | `gold/product_sales` | Product/category sales and order metrics. |

### Windows Spark Prerequisites

For local Windows Parquet writes, configure:

- Java 17 (`JAVA_HOME`);
- Hadoop helper directory (`HADOOP_HOME`) containing `bin/winutils.exe` and
  `bin/hadoop.dll`.

The current local setup uses these paths:

```powershell
$env:JAVA_HOME = "C:\Program Files\Microsoft\jdk-17.0.20.8-hotspot"
$env:HADOOP_HOME = "C:\hadoop"
$env:PATH = "$env:JAVA_HOME\bin;$env:HADOOP_HOME\bin;$env:PATH"
```

## RAG Design

The RAG flow is intentionally auditable:

```text
Question + active filters
          |
          v
Filtered dataframe
          |
          v
SalesKnowledgeBase documents
  (overview, region, category, segment, product)
          |
          v
Deterministic relevance scoring
          |
          v
Top 5 evidence sources
          |
          +--> returned to the user
          |
          v
Gemini prompt with evidence and citation instruction
```

Example API response shape:

```json
{
  "success": true,
  "message": "Grounded AI response generated.",
  "data": "West is the leading region ... [region-West]",
  "sources": [
    {
      "id": "region-West",
      "title": "Region: West",
      "content": "Region 'West' generated $710,219.68 in sales.",
      "score": 1.2345
    }
  ]
}
```

## API Reference

Start the API:

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.api:app --host 127.0.0.1 --port 8000
```

Open interactive documentation at http://127.0.0.1:8000/docs.

| Method | Route | Purpose |
|---|---|---|
| `GET` | `/` | API identity and version. |
| `GET` | `/health` | Health status, loaded record count, and Gemini configuration status. |
| `GET` | `/years` | Available Year filter values. |
| `GET` | `/regions` | Available Region filter values. |
| `GET` | `/categories` | Available Category filter values. |
| `GET` | `/segments` | Available Segment filter values. |
| `GET` | `/summary` | KPI summary for active filters. |
| `GET` | `/monthly-sales` | Monthly sales records for active filters. |
| `GET` | `/region-sales` | Regional sales records for active filters. |
| `GET` | `/category-sales` | Category sales records for active filters. |
| `GET` | `/top-products` | Top product sales records for active filters. |
| `POST` | `/ai/chat` | Grounded Gemini answer plus ranked RAG sources. |
| `POST` | `/ai/explain-chart` | Gemini chart explanation. |
| `GET` | `/ai/report` | Gemini executive report for active filters. |

Analytics routes accept these query parameters:

```text
year=All|2015|2016|2017|2018
region=All|Central|East|South|West
category=All|Furniture|Office Supplies|Technology
segment=All|Consumer|Corporate|Home Office
```

## Local Setup

### 1. Prerequisites

- Python 3.11 or later;
- Java 17 for Spark;
- a Gemini API key only if using AI chat or AI reports.

### 2. Create and Activate a Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. Configure Environment Variables

Create `.env` in the repository root:

```env
# Required for AI Strategy Studio and AI board reports
GEMINI_API_KEY=replace_with_your_private_key

# Uses a current model alias rather than a retired fixed model
GEMINI_MODEL=gemini-flash-latest

# Optional data-source override
DATASET_PATH=data/train.csv

# Browser origins allowed to call FastAPI
CORS_ORIGINS=http://127.0.0.1:8501,http://localhost:8501
```

Never commit `.env` or paste keys into issues, chat, or pull requests.

### 4. Run the Application

Start the API in one terminal:

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.api:app --host 127.0.0.1 --port 8000
```

Start the organization workspace in another terminal:

```powershell
.\.venv\Scripts\python.exe -m streamlit run frontend\app.py --server.port 8501
```

Open:

- Workspace: http://127.0.0.1:8501
- OpenAPI docs: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

## Validation

Compile Python modules:

```powershell
.\.venv\Scripts\python.exe -m compileall -q backend frontend tests
```

The retrieval tests use pytest-style functions. Install pytest in a local
development environment before running them:

```powershell
.\.venv\Scripts\python.exe -m pip install pytest
.\.venv\Scripts\python.exe -m pytest tests\test_retriever.py
```

Run the terminal analytics demonstration:

```powershell
.\.venv\Scripts\python.exe test.py
```

## Security and Reliability Notes

- Gemini keys live only in ignored `.env`.
- FastAPI loads the CSV once at startup and exposes `/health` for operations.
- CORS is configurable; it does not use wildcard origins with credentials.
- Invalid year values return a client error rather than failing silently.
- Gemini is initialized only when an AI operation is requested.
- The RAG source list is returned to the UI, making AI factual context visible.
- Spark output, virtual environments, and local secrets remain untracked.

## Current Scope and Next Steps

InsightAI currently provides sales analytics, grounded AI, executive reporting,
and batch Spark transformation. The following are natural production extensions:

- PostgreSQL/warehouse-backed storage instead of CSV startup loading;
- scheduled or streaming Spark ingestion;
- authentication, organization/tenant isolation, and role-based access;
- persistent vector search for larger knowledge corpora;
- experiment tracking and model monitoring for forecasting;
- CI/CD, Docker images, observability, and cloud deployment;
- expanded automated coverage for loader, analytics, API, and UI behavior.

## Author

**Amisha Patel**

Integrated M.Sc. Mathematics, National Institute of Technology Rourkela
GitHub: https://github.com/amishapatel20

---

If InsightAI helps you explore the intersection of analytics, data engineering,
and grounded AI, consider starring the repository.
