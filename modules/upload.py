import streamlit as st
import pandas as pd


def upload_csv():
    uploaded_file = st.file_uploader(
        "Upload your CSV file",
        type=["csv"]
    )

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

        st.success("CSV uploaded successfully!")

        return df

    return None