import streamlit as st
import pandas as pd
import plotly.express as px

# Page Title
st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("📊 Sales Dashboard")

# Read CSV File
df = pd.read_csv("sample_data.csv")

# Metrics
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = len(df)

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"₹{total_sales}")
col2.metric("Total Profit", f"₹{total_profit}")
col3.metric("Total Orders", total_orders)

st.divider()

# Line Chart
st.subheader("Sales Trend")

line_chart = px.line(
    df,
    x="Month",
    y="Sales",
    markers=True
)

st.plotly_chart(line_chart, use_container_width=True)

# Bar Chart
st.subheader("Profit by Month")

bar_chart = px.bar(
    df,
    x="Month",
    y="Profit",
    color="Month"
)

st.plotly_chart(bar_chart, use_container_width=True)

# Pie Chart
st.subheader("Sales Distribution")

pie_chart = px.pie(
    df,
    names="Month",
    values="Sales"
)

st.plotly_chart(pie_chart, use_container_width=True)

st.success("Dashboard Loaded Successfully!")
