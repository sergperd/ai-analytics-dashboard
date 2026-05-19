import streamlit as st

from ui.sidebar import render_sidebar
from ui.layout import render_header, render_empty_state
from modules.kpis import show_kpis
from modules.charts import show_charts
from modules.insights import show_insights


st.set_page_config(
    page_title="AI Analytics Dashboard",
    layout="wide"
)


render_header()

df = render_sidebar()

if df is not None:
    show_kpis(df)

    tab1, tab2, tab3 = st.tabs(
        ["Insights", "Charts", "Data Preview"]
    )

    with tab1:
        show_insights(df)

    with tab2:
        show_charts(df)

    with tab3:
        st.dataframe(df, use_container_width=True)

else:
    render_empty_state()