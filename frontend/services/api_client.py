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

    except requests.exceptions.HTTPError as e:

        st.error(f"HTTP Error : {e}")

    except Exception as e:

        st.error(str(e))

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