import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="E-Commerce Dashboard", page_icon="🛒", layout="wide")

df = pd.read_csv("Ecommerce_Sales_Data.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Sidebar
st.sidebar.title("🛒 E-Commerce Dashboard")

page = st.sidebar.radio(
    "Select Section",
    ["Dashboard", "Sales Analysis", "Product Analysis", "Date Analysis"]
)

st.sidebar.subheader("Filters")

categories = st.sidebar.multiselect(
    "Category", df["Category"].unique(), default=df["Category"].unique()
)

genders = st.sidebar.multiselect(
    "Gender", df["Gender"].unique(), default=df["Gender"].unique()
)

cities = st.sidebar.multiselect(
    "City", df["City"].unique(), default=df["City"].unique()
)

age = st.sidebar.slider(
    "Age",
    int(df["Age"].min()),
    int(df["Age"].max()),
    (int(df["Age"].min()), int(df["Age"].max()))
)

filtered = df[
    (df["Category"].isin(categories)) &
    (df["Gender"].isin(genders)) &
    (df["City"].isin(cities)) &
    (df["Age"].between(age[0], age[1]))
]


# Dashboard
if page == "Dashboard":

    st.title("🛒 E-Commerce Sales Analysis Dashboard")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Sales", f"₹{filtered['Sales'].sum():,.0f}")
    c2.metric("Total Profit", f"₹{filtered['Profit'].sum():,.0f}")
    c3.metric("Total Orders", f"{filtered['Order_ID'].nunique():,}")
    c4.metric("Quantity Sold", f"{filtered['Quantity'].sum():,}")

    sales = filtered.groupby("Category")["Sales"].sum()

    st.subheader("Sales by Category")
    st.bar_chart(sales)

    c1, c2 = st.columns(2)

    with c1:
        city_sales = (
            filtered.groupby("City")["Sales"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )
        st.subheader("Top 10 Cities by Sales")
        st.bar_chart(city_sales)

    with c2:
        st.subheader("Customers by Gender")
        st.bar_chart(filtered["Gender"].value_counts())

    payment = filtered["Payment_Method"].value_counts()

    st.subheader("Payment Method")

    fig, ax = plt.subplots(figsize=(4, 3))

    ax.pie(
        payment.values,
        labels=payment.index,
        autopct="%1.1f%%",
        colors=["skyblue", "lightgreen", "salmon", "gold"],
        startangle=90
    )

    ax.axis("equal")
    st.pyplot(fig, width="content")


# Sales Analysis
elif page == "Sales Analysis":

    st.title("Sales Analysis")

    sales = filtered.groupby("Category")["Sales"].sum()

    st.subheader("Sales by Category")
    st.bar_chart(sales)

    city_sales = (
        filtered.groupby("City")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    st.subheader("Top 10 Cities by Sales")
    st.bar_chart(city_sales)

    gender_sales = filtered.groupby("Gender")["Sales"].sum()

    st.subheader("Sales by Gender")
    st.bar_chart(gender_sales)

    age_sales = filtered.groupby("Age")["Sales"].sum()

    st.subheader("Sales by Age")
    st.line_chart(age_sales)

    st.subheader("Sales Statistics")

    c1, c2, c3 = st.columns(3)

    c1.metric("Average Sales", f"₹{np.mean(filtered['Sales']):,.0f}")
    c2.metric("Highest Sale", f"₹{np.max(filtered['Sales']):,.0f}")
    c3.metric("Lowest Sale", f"₹{np.min(filtered['Sales']):,.0f}")


# Product Analysis
elif page == "Product Analysis":

    st.title("Product Analysis")

    product_sales = (
        filtered.groupby("Product")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    st.subheader("Top 10 Products by Sales")
    st.bar_chart(product_sales)

    product_quantity = (
        filtered.groupby("Product")["Quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    st.subheader("Top 10 Products by Quantity")
    st.bar_chart(product_quantity)

    st.subheader("Category Performance")

    category_data = filtered.groupby("Category").agg(
        Sales=("Sales", "sum"),
        Quantity=("Quantity", "sum"),
        Profit=("Profit", "sum")
    )

    st.dataframe(category_data, width="stretch")


# Date Analysis
elif page == "Date Analysis":

    st.title("Date Analysis")

    monthly = filtered.set_index("Order_Date")

    st.subheader("Monthly Sales")
    st.line_chart(monthly["Sales"].resample("ME").sum())

    st.subheader("Monthly Profit")
    st.line_chart(monthly["Profit"].resample("ME").sum())

    st.subheader("Monthly Orders")
    st.line_chart(monthly["Order_ID"].resample("ME").nunique())