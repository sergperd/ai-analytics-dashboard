import streamlit as st


def show_kpis(df):
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="Rows",
            value=df.shape[0]
        )

    with col2:
        st.metric(
            label="Columns",
            value=df.shape[1]
        )

    with col3:
        st.metric(
            label="Missing Values",
            value=df.isnull().sum().sum()
        )