import streamlit as st

from services.api_client import (
    get_years,
    get_regions,
    get_categories,
    get_segments,
    refresh_cache
)


def _reset_filters():
    """Create a fresh set of filter widgets on the next page run."""
    refresh_cache()
    st.session_state.filter_version = st.session_state.get("filter_version", 0) + 1


def render_filters():

    years = get_years()
    regions = get_regions()
    categories = get_categories()
    segments = get_segments()

    if not all([years, regions, categories, segments]):
        st.error("Filter options are unavailable. Confirm the API is running.")
        return get_active_filters()

    st.markdown("### 🔍 Filters")

    version = st.session_state.get("filter_version", 0)
    c1, c2, c3, c4, c5 = st.columns([1, 1, 1, 1, 0.5])

    with c1:

        year = st.selectbox(
            "Year",
            years,
            key=f"filter_year_{version}",
        )

    with c2:

        region = st.selectbox(
            "Region",
            regions,
            key=f"filter_region_{version}",
        )

    with c3:

        category = st.selectbox(
            "Category",
            categories,
            key=f"filter_category_{version}",
        )

    with c4:

        segment = st.selectbox(
            "Segment",
            segments,
            key=f"filter_segment_{version}",
        )

    with c5:

        st.write("")

        st.write("")

        st.button(
            "Reset",
            use_container_width=True,
            on_click=_reset_filters,
        )

    filters = {"year": year, "region": region, "category": category, "segment": segment}
    st.session_state.active_filters = filters
    return filters


def get_active_filters():
    """Return the persisted filters so every page uses the same business scope."""
    return st.session_state.get(
        "active_filters",
        {"year": "All", "region": "All", "category": "All", "segment": "All"},
    )