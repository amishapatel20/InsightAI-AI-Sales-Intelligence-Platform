import streamlit as st

from services.api_client import (
    get_years,
    get_regions,
    get_categories,
    get_segments,
    refresh_cache
)


def render_filters():

    years = get_years()
    regions = get_regions()
    categories = get_categories()
    segments = get_segments()

    st.markdown("### 🔍 Filters")

    c1, c2, c3, c4, c5 = st.columns([1, 1, 1, 1, 0.5])

    with c1:

        year = st.selectbox(
            "Year",
            years
        )

    with c2:

        region = st.selectbox(
            "Region",
            regions
        )

    with c3:

        category = st.selectbox(
            "Category",
            categories
        )

    with c4:

        segment = st.selectbox(
            "Segment",
            segments
        )

    with c5:

        st.write("")

        st.write("")

        if st.button("🔄"):

            refresh_cache()

            st.rerun()

    return {

        "year": year,

        "region": region,

        "category": category,

        "segment": segment

    }