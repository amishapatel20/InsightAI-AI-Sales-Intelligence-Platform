import requests
import streamlit as st

BASE_URL = "http://127.0.0.1:8000"

TIMEOUT = 15


# ==========================================================
# Generic Request
# ==========================================================

def _request(endpoint, params=None):

    try:

        response = requests.get(
            f"{BASE_URL}{endpoint}",
            params=params,
            timeout=TIMEOUT
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.ConnectionError:

        st.error("❌ Backend server is not running.")

    except requests.exceptions.Timeout:

        st.error("Request timed out.")

    except requests.exceptions.HTTPError as error:
        try:
            detail = error.response.json().get("detail", str(error))
        except ValueError:
            detail = str(error)
        st.error(detail)

    except requests.exceptions.RequestException as error:
        st.error(f"Request failed: {error}")

    return None


# ==========================================================
# Filter Metadata
# ==========================================================

@st.cache_data(show_spinner=False)
def get_years():
    return _request("/years")


@st.cache_data(show_spinner=False)
def get_regions():
    return _request("/regions")


@st.cache_data(show_spinner=False)
def get_categories():
    return _request("/categories")


@st.cache_data(show_spinner=False)
def get_segments():
    return _request("/segments")


# ==========================================================
# Summary
# ==========================================================

@st.cache_data(show_spinner=False)
def get_summary(
    year="All",
    region="All",
    category="All",
    segment="All"
):

    return _request(
        "/summary",
        {
            "year": year,
            "region": region,
            "category": category,
            "segment": segment
        }
    )


# ==========================================================
# Monthly Sales
# ==========================================================

@st.cache_data(show_spinner=False)
def get_monthly_sales(
    year="All",
    region="All",
    category="All",
    segment="All"
):

    return _request(
        "/monthly-sales",
        {
            "year": year,
            "region": region,
            "category": category,
            "segment": segment
        }
    )


# ==========================================================
# Region Sales
# ==========================================================

@st.cache_data(show_spinner=False)
def get_region_sales(
    year="All",
    region="All",
    category="All",
    segment="All"
):

    return _request(
        "/region-sales",
        {
            "year": year,
            "region": region,
            "category": category,
            "segment": segment
        }
    )


# ==========================================================
# Category Sales
# ==========================================================

@st.cache_data(show_spinner=False)
def get_category_sales(
    year="All",
    region="All",
    category="All",
    segment="All"
):

    return _request(
        "/category-sales",
        {
            "year": year,
            "region": region,
            "category": category,
            "segment": segment
        }
    )


# ==========================================================
# Top Products
# ==========================================================

@st.cache_data(show_spinner=False)
def get_top_products(
    year="All",
    region="All",
    category="All",
    segment="All"
):

    return _request(
        "/top-products",
        {
            "year": year,
            "region": region,
            "category": category,
            "segment": segment
        }
    )


# ==========================================================
# Refresh Cache
# ==========================================================

def refresh_cache():

    st.cache_data.clear()


def ask_ai(question, year="All", region="All", category="All", segment="All"):
    """Send a grounded business question to the AI copilot."""
    try:
        response = requests.post(
            f"{BASE_URL}/ai/chat",
            json={
                "question": question,
                "year": year,
                "region": region,
                "category": category,
                "segment": segment,
            },
            timeout=45,
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.ConnectionError:
        st.error("Backend server is not running.")
    except requests.exceptions.Timeout:
        st.error("The AI request timed out.")
    except requests.exceptions.HTTPError as error:
        detail = error.response.json().get("detail", str(error))
        st.error(detail)
    except requests.exceptions.RequestException as error:
        st.error(f"AI request failed: {error}")
    return None


def get_ai_report(year="All", region="All", category="All", segment="All"):
    return _request(
        "/ai/report",
        {"year": year, "region": region, "category": category, "segment": segment},
    )