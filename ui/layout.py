import streamlit as st


def render_header():
    st.title("AI Analytics Dashboard")
    st.caption(
        "Upload, explore, visualize, and understand your data with AI-powered analytics."
    )


def render_empty_state():
    st.info(
        "Upload a CSV file from the sidebar to start analyzing your data."
    )