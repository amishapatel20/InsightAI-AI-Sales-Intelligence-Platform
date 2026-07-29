# 🚀 InsightAI – AI Sales Intelligence Platform

> An AI-powered Sales Intelligence Platform that combines Business Intelligence, Data Analytics, Machine Learning, and Large Language Models (LLMs) to transform raw sales data into actionable business insights.

![Python](https://img.shields.io/badge/Python-3.11+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Gemini](https://img.shields.io/badge/Google-Gemini-orange)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

---

# 📌 Overview

Modern businesses generate enormous amounts of sales data every day. However, transforming this data into meaningful business insights often requires technical expertise and manual analysis.

**InsightAI** bridges this gap by combining traditional analytics with Artificial Intelligence to provide:

- Interactive Sales Dashboards
- Business KPI Monitoring
- AI-generated Executive Summaries
- Natural Language Business Intelligence
- Automated Sales Reports
- Intelligent Data Exploration

The goal is to enable business users to ask questions in plain English and instantly receive data-driven insights.

---

# 🎯 Problem Statement

Organizations face several challenges:

- Difficulty identifying sales trends
- Manual report generation
- Lack of real-time decision support
- Complex SQL or BI tools required
- Time-consuming business analysis

InsightAI addresses these challenges through AI-powered analytics and conversational business intelligence.

---

# ✨ Features

## 📊 Sales Analytics

- KPI Dashboard
- Total Revenue
- Profit Analysis
- Sales Trends
- Monthly Sales Performance
- Regional Sales Analysis
- Category-wise Analysis
- Top Performing Products
- Interactive Visualizations

---

## 🤖 AI Business Intelligence

- Executive Sales Summary
- AI Chat Assistant
- Chart Explanation
- Business Insight Generation
- Natural Language Queries
- Automated Report Generation

---

## 📈 REST APIs

FastAPI-powered backend exposing analytics APIs including:

```
/summary
/monthly-sales
/region-sales
/category-sales
/top-products

/ai/dashboard-summary
/ai/chat
/ai/explain-chart
/ai/report
```

---

# 🏗️ Project Architecture

```
InsightAI
│
├── backend
│   ├── analytics
│   ├── services
│   ├── llm
│   ├── api.py
│   ├── config.py
│   └── models
│
├── frontend
│   ├── dashboard.py
│   ├── pages
│   ├── services
│   └── components
│
├── data
│
├── requirements.txt
│
└── README.md
```

---

# ⚙️ Technology Stack

## Backend

- Python
- FastAPI
- Pandas
- NumPy
- Plotly
- Pydantic

## AI

- Google Gemini
- Prompt Engineering
- LLM-based Business Analytics

## Frontend

- Streamlit

## Data Processing

- Pandas
- NumPy

---

# 📊 Analytics Implemented

### Business KPIs

- Revenue
- Profit
- Orders
- Customers

### Sales Analysis

- Monthly Sales Trend
- Regional Performance
- Product Categories
- Best Selling Products

### Visualizations

- Line Charts
- Bar Charts
- KPI Cards

---

# 🤖 AI Modules

The project includes a modular AI architecture consisting of:

```
AI Engine
│
├── Prompt Builder
├── Gemini Client
├── AI Service
└── Analytics Service
```

The AI module is designed to:

- Explain dashboard metrics
- Answer business questions
- Generate executive summaries
- Create business reports

---

# 📁 API Design

Example APIs:

## Analytics

```
GET /summary

GET /monthly-sales

GET /region-sales

GET /category-sales

GET /top-products
```

## AI

```
POST /ai/chat

POST /ai/dashboard-summary

POST /ai/explain-chart

POST /ai/report
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/amishapatel20/InsightAI-AI-Sales-Intelligence-Platform.git
```

Move into project

```bash
cd InsightAI-AI-Sales-Intelligence-Platform
```

Create virtual environment

```bash
python -m venv venv
```

Activate environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file.

```
GEMINI_API_KEY=YOUR_API_KEY

GEMINI_MODEL=gemini-2.5-flash
```

---

# ▶️ Running Backend

```
uvicorn backend.api:app --reload
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

# ▶️ Running Frontend

```
streamlit run frontend/dashboard.py
```

---

# 📈 Future Roadmap

The project is actively being enhanced with advanced analytics and AI capabilities.

### Predictive Analytics

- Sales Forecasting
- Revenue Prediction
- Demand Forecasting
- Time Series Models

---

### Machine Learning

- Customer Segmentation
- RFM Analysis
- Recommendation Engine
- Churn Prediction
- Anomaly Detection

---

### AI Enhancements

- Conversational Business Copilot
- Explainable AI
- Root Cause Analysis
- Automated Business Recommendations
- Executive PowerPoint Generation
- PDF Report Generation

---

### Data Engineering

- PostgreSQL
- Data Warehouse
- ETL Pipelines
- Automated Data Refresh

---

### Deployment

- Docker
- GitHub Actions
- CI/CD
- AWS / Azure Deployment
- Authentication
- Role Based Access

---

# 📌 Current Status

### Completed

- Backend Architecture
- Analytics Engine
- REST APIs
- AI Module Architecture
- Dashboard Foundation
- Data Processing Pipeline

### In Progress

- Gemini Integration Finalization
- Frontend AI Integration
- Predictive Analytics
- Production Deployment

---

# 💡 Potential Use Cases

- Retail Sales Analytics
- Business Intelligence
- Executive Dashboards
- Sales Monitoring
- Revenue Analysis
- AI Decision Support
- Management Reporting

---

# 👩‍💻 Author

**Amisha Patel**

Integrated M.Sc. Mathematics  
National Institute of Technology Rourkela

GitHub:
https://github.com/amishapatel20

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
