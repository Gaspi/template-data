import streamlit as st
import pandas as pd
import plotly.express as px
import io

st.set_page_config(page_title="Data Exploration Dashboard", layout="wide")

st.title("📊 Data Exploration Dashboard")

st.write("""
Upload a CSV file, explore the data interactively,
and generate a **static HTML report** containing summary statistics and charts.
""")

df = pd.read_csv("data/titanic.csv")

# -----------------------
# Tabs
# -----------------------
tab_overview, tab_finance, tab_geo = st.tabs(
    ["📊 Overview", "💰 Financials", "🌍 Geography"]
)

# =======================
# TAB 1 — OVERVIEW
# =======================
with tab_overview:
    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("Dataset Preview")
        st.dataframe(df.head(), use_container_width=True)

        st.subheader("📈 Summary Statistics")
        st.write(df.describe(include="all"))

    with col2:
        st.subheader("Key Metrics")
        st.metric("Passengers", len(df))
        st.metric("Avg age", int(df["Age"].mean()))
        st.metric("Avg fare", f"${df['Fare'].mean():,.0f}")

    st.subheader("Company Size Distribution")
    fig = px.histogram(
        df,
        x="Age",
        nbins=20,
        title="Distribution of Employees"
    )
    st.plotly_chart(fig, use_container_width=True)


with tab_finance:

    # ----------------------------
    # Column selection for plotting
    # ----------------------------
    st.subheader("📊 Quick Visualization")

    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
    cat_cols = df.select_dtypes(include=['object', 'category']).columns

    col1, col2 = st.columns(2)
    x_col = col1.selectbox("X-axis", options=numeric_cols)
    y_col = col2.selectbox("Y-axis", options=numeric_cols)

    fig = px.scatter(df, x=x_col, y=y_col, title=f"{x_col} vs {y_col}")
    st.plotly_chart(fig, use_container_width=True)

