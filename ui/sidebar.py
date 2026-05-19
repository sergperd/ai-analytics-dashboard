import streamlit as st
import pandas as pd


def render_sidebar():
    st.sidebar.title("AI Analytics")
    st.sidebar.caption("Upload and explore your dataset")

    uploaded_file = st.sidebar.file_uploader(
        "Upload CSV file",
        type=["csv"]
    )

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.sidebar.success("CSV uploaded successfully!")

        st.sidebar.divider()
        st.sidebar.subheader("Filters")

        categorical_columns = df.select_dtypes(
            include=["object"]
        ).columns

        filtered_df = df.copy()

        for column in categorical_columns:
            selected_values = st.sidebar.multiselect(
                f"Filter by {column}",
                options=df[column].dropna().unique(),
                default=df[column].dropna().unique()
            )

            filtered_df = filtered_df[
                filtered_df[column].isin(selected_values)
            ]

        return filtered_df

    return None