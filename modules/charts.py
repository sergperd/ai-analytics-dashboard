import streamlit as st
import plotly.express as px


def show_charts(df):
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns

    if len(numeric_columns) < 2:
        st.warning("This dataset needs at least two numeric columns.")
        return

    st.subheader("Custom Chart")

    chart_type = st.selectbox(
        "Select chart type",
        ["Scatter Plot", "Line Chart", "Bar Chart"]
    )

    x_axis = st.selectbox(
        "Select X-axis",
        numeric_columns
    )

    y_axis = st.selectbox(
        "Select Y-axis",
        numeric_columns,
        index=1
    )

    if chart_type == "Scatter Plot":
        fig = px.scatter(
            df,
            x=x_axis,
            y=y_axis,
            title=f"{y_axis} vs {x_axis}"
        )

    elif chart_type == "Line Chart":
        fig = px.line(
            df,
            x=x_axis,
            y=y_axis,
            title=f"{y_axis} vs {x_axis}"
        )

    else:
        fig = px.bar(
            df,
            x=x_axis,
            y=y_axis,
            title=f"{y_axis} by {x_axis}"
        )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Data Distribution")

    distribution_column = st.selectbox(
        "Select column for distribution",
        numeric_columns
    )

    hist_fig = px.histogram(
        df,
        x=distribution_column,
        title=f"Distribution of {distribution_column}"
    )

    st.plotly_chart(hist_fig, use_container_width=True)

    st.subheader("Correlation Matrix")

    correlation = df[numeric_columns].corr()

    corr_fig = px.imshow(
        correlation,
        text_auto=True,
        title="Correlation Between Numeric Variables"
    )

    st.plotly_chart(corr_fig, use_container_width=True)