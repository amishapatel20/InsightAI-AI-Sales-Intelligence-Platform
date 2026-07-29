import pandas as pd
import streamlit as st


def product_table(data):

    df = pd.DataFrame(data)

    st.subheader("🏆 Top Products")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )