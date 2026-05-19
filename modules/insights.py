import streamlit as st


def show_insights(df):
    numeric_df = df.select_dtypes(include="number")

    st.subheader("Automatic Insights")

    if numeric_df.empty:
        st.warning("No numeric columns available for insights.")
        return

    total_rows = df.shape[0]
    total_columns = df.shape[1]
    missing_values = df.isnull().sum().sum()

    averages = numeric_df.mean()
    highest_average_column = averages.idxmax()
    highest_average_value = averages.max()

    variation = numeric_df.std()
    most_variable_column = variation.idxmax()
    most_variable_value = variation.max()

    col1, col2 = st.columns(2)

    with col1:
        st.info(
            f"""
            **Dataset Summary**

            Rows: {total_rows}

            Columns: {total_columns}

            Missing values: {missing_values}
            """
        )

    with col2:
        st.success(
            f"""
            **Key Findings**

            Highest average: {highest_average_column}

            Average value: {highest_average_value:.2f}

            Most variable column: {most_variable_column}

            Standard deviation: {most_variable_value:.2f}
            """
        )