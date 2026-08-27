"""
dashboard_engine.py
-----------------------------------------
Smart Sales Analyzer Pro v3
Business Intelligence Engine
"""

from pathlib import Path

import pandas as pd
import streamlit as st


# ============================================================
# LOAD DEFAULT SALES DATA
# ============================================================

@st.cache_data(show_spinner="Loading Sales Data...")
def load_dashboard_data():
    """
    Load the default sales dataset from:
    data/Sales_Data.csv
    """

    file_path = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "Sales_Data.csv"
    )

    df = pd.read_csv(file_path)

    if "Invoice Date" in df.columns:
        df["Invoice Date"] = pd.to_datetime(
            df["Invoice Date"],
            errors="coerce"
        )

    return df


# ============================================================
# DASHBOARD KPIs
# ============================================================

def calculate_dashboard_kpis(df):
    """
    Calculate Dashboard KPIs.
    """

    total_sales = (
        df["Net Sales"].sum()
        if "Net Sales" in df.columns
        else 0
    )

    total_profit = (
        df["Profit"].sum()
        if "Profit" in df.columns
        else 0
    )

    total_orders = (
        df["Invoice No"].nunique()
        if "Invoice No" in df.columns
        else len(df)
    )

    profit_margin = (
        (total_profit / total_sales) * 100
        if total_sales > 0
        else 0
    )

    quantity_sold = (
        df["Quantity"].sum()
        if "Quantity" in df.columns
        else 0
    )

    average_order_value = (
        total_sales / total_orders
        if total_orders > 0
        else 0
    )

    # --------------------------------------------------------
    # Best Region
    # --------------------------------------------------------

    if "Region" in df.columns and "Net Sales" in df.columns:
        best_region = (
            df.groupby("Region")["Net Sales"]
            .sum()
            .idxmax()
        )
    else:
        best_region = "N/A"

    # --------------------------------------------------------
    # Best Brand
    # --------------------------------------------------------

    if "Brand" in df.columns and "Net Sales" in df.columns:
        best_brand = (
            df.groupby("Brand")["Net Sales"]
            .sum()
            .idxmax()
        )
    else:
        best_brand = "N/A"

    # --------------------------------------------------------
    # Best Product
    # --------------------------------------------------------

    if "Product" in df.columns and "Net Sales" in df.columns:
        best_product = (
            df.groupby("Product")["Net Sales"]
            .sum()
            .idxmax()
        )
    else:
        best_product = "N/A"

    return {
        "Total Sales": total_sales,
        "Total Profit": total_profit,
        "Total Orders": total_orders,
        "Profit Margin %": round(profit_margin, 2),
        "Quantity Sold": quantity_sold,
        "Average Order Value": round(average_order_value, 2),
        "Best Region": best_region,
        "Best Brand": best_brand,
        "Best Product": best_product,
    }


# ============================================================
# EXECUTIVE SUMMARY
# ============================================================

def executive_summary(kpis):
    """
    Generate Executive Summary.
    """

    summary = f"""
### 🤖 Executive Summary

**Business Snapshot**

- 💰 Total Sales: ₹ {kpis['Total Sales']:,.2f}

- 📈 Total Profit: ₹ {kpis['Total Profit']:,.2f}

- 📊 Profit Margin: {kpis['Profit Margin %']}%

- 🏆 Best Region: {kpis['Best Region']}

- 🥇 Best Brand: {kpis['Best Brand']}

- 📦 Best Product: {kpis['Best Product']}

- 📦 Quantity Sold: {kpis['Quantity Sold']:,}

- 🧾 Average Order Value: ₹ {kpis['Average Order Value']:,.2f}

### Recommendation

✅ Continue focusing on **{kpis['Best Region']}** region.

✅ Increase inventory of **{kpis['Best Brand']}** products.

✅ Prioritize high-performing product **{kpis['Best Product']}**.

✅ Monitor profitability while maintaining sales growth.
"""

    return summary


# ============================================================
# BUSINESS INSIGHTS
# ============================================================

def generate_business_insights(df, kpis):
    """
    Generate Business Insights.
    """

    # --------------------------------------------------------
    # Best Customer
    # --------------------------------------------------------

    if (
        "Customer Name" in df.columns
        and "Net Sales" in df.columns
    ):
        top_customer = (
            df.groupby("Customer Name")["Net Sales"]
            .sum()
            .idxmax()
        )
    else:
        top_customer = "N/A"

    # --------------------------------------------------------
    # Best Product
    # --------------------------------------------------------

    if (
        "Product" in df.columns
        and "Net Sales" in df.columns
    ):
        top_product = (
            df.groupby("Product")["Net Sales"]
            .sum()
            .idxmax()
        )
    else:
        top_product = "N/A"

    # --------------------------------------------------------
    # Highest Profit Month
    # --------------------------------------------------------

    if (
        "Invoice Date" in df.columns
        and "Profit" in df.columns
    ):

        month_profit = (
            df.groupby(
                df["Invoice Date"].dt.month_name()
            )["Profit"]
            .sum()
        )

        best_month = month_profit.idxmax()

    else:
        best_month = "N/A"

    # --------------------------------------------------------
    # Highest Sales Product Value
    # --------------------------------------------------------

    if (
        "Product" in df.columns
        and "Net Sales" in df.columns
    ):

        product_sales = (
            df.groupby("Product")["Net Sales"]
            .sum()
            .sort_values(ascending=False)
        )

        top_product_sales = product_sales.iloc[0]

    else:
        top_product_sales = 0

    # --------------------------------------------------------
    # Business Insights
    # --------------------------------------------------------

    insights = f"""
## 💡 Business Insights

🏆 **Best Region:** {kpis["Best Region"]}

🥇 **Best Brand:** {kpis["Best Brand"]}

📦 **Top Product:** {top_product}

💰 **Top Product Sales:** ₹ {top_product_sales:,.2f}

👤 **Top Customer:** {top_customer}

📈 **Highest Profit Month:** {best_month}

### 📌 Recommendation

✅ Continue investing in **{kpis["Best Region"]}** region.

✅ Increase inventory for **{kpis["Best Brand"]}**.

✅ Prioritize the best-selling product **{top_product}**.

✅ Strengthen relationships with **{top_customer}**.

✅ Monitor product-level profitability and sales trends.
"""

    return insights


# ============================================================
# BUSINESS HEALTH SCORE
# ============================================================

def business_health_score(kpis):
    """
    Generate Business Health Score.
    """

    score = 100
    status = {}

    # --------------------------------------------------------
    # Profit Margin
    # --------------------------------------------------------

    if kpis["Profit Margin %"] >= 20:

        status["Profit Margin"] = "🟢 Healthy"

    elif kpis["Profit Margin %"] >= 10:

        status["Profit Margin"] = "🟡 Moderate"

        score -= 5

    else:

        status["Profit Margin"] = "🔴 Needs Attention"

        score -= 15

    # --------------------------------------------------------
    # Average Order Value
    # --------------------------------------------------------

    if kpis["Average Order Value"] >= 10000:

        status["Average Order Value"] = "🟢 Excellent"

    elif kpis["Average Order Value"] >= 5000:

        status["Average Order Value"] = "🟡 Moderate"

        score -= 5

    else:

        status["Average Order Value"] = "🔴 Low"

        score -= 10

    # --------------------------------------------------------
    # Sales
    # --------------------------------------------------------

    if kpis["Total Sales"] >= 10_000_000:

        status["Sales"] = "🟢 Strong"

    else:

        status["Sales"] = "🟡 Growing"

        score -= 5

    # --------------------------------------------------------
    # Region
    # --------------------------------------------------------

    status["Best Region"] = (
        f"🟢 {kpis['Best Region']}"
    )

    # --------------------------------------------------------
    # Brand
    # --------------------------------------------------------

    status["Best Brand"] = (
        f"🟢 {kpis['Best Brand']}"
    )

    # --------------------------------------------------------
    # Product
    # --------------------------------------------------------

    status["Best Product"] = (
        f"🟢 {kpis['Best Product']}"
    )

    return score, status


# ============================================================
# AI BUSINESS CONTEXT
# ============================================================

def prepare_ai_context(df, kpis):
    """
    Prepare detailed business context for AI.

    Includes:
    - Business KPIs
    - Region sales
    - Brand sales
    - Category sales
    - Product sales
    - Product profit
    - Product quantity
    - Customer sales
    - Monthly sales
    """

    # ========================================================
    # REGION SALES
    # ========================================================

    if (
        "Region" in df.columns
        and "Net Sales" in df.columns
    ):

        region_sales = (
            df.groupby("Region")["Net Sales"]
            .sum()
            .sort_values(ascending=False)
        )

    else:

        region_sales = pd.Series(
            dtype="float64"
        )

    # ========================================================
    # BRAND SALES
    # ========================================================

    if (
        "Brand" in df.columns
        and "Net Sales" in df.columns
    ):

        brand_sales = (
            df.groupby("Brand")["Net Sales"]
            .sum()
            .sort_values(ascending=False)
        )

    else:

        brand_sales = pd.Series(
            dtype="float64"
        )

    # ========================================================
    # CATEGORY SALES
    # ========================================================

    if (
        "Category" in df.columns
        and "Net Sales" in df.columns
    ):

        category_sales = (
            df.groupby("Category")["Net Sales"]
            .sum()
            .sort_values(ascending=False)
        )

    else:

        category_sales = pd.Series(
            dtype="float64"
        )

    # ========================================================
    # PRODUCT SALES
    # ========================================================

    if (
        "Product" in df.columns
        and "Net Sales" in df.columns
    ):

        product_sales = (
            df.groupby("Product")["Net Sales"]
            .sum()
            .sort_values(ascending=False)
        )

    else:

        product_sales = pd.Series(
            dtype="float64"
        )

    # ========================================================
    # PRODUCT PROFIT
    # ========================================================

    if (
        "Product" in df.columns
        and "Profit" in df.columns
    ):

        product_profit = (
            df.groupby("Product")["Profit"]
            .sum()
            .sort_values(ascending=False)
        )

    else:

        product_profit = pd.Series(
            dtype="float64"
        )

    # ========================================================
    # PRODUCT QUANTITY
    # ========================================================

    if (
        "Product" in df.columns
        and "Quantity" in df.columns
    ):

        product_quantity = (
            df.groupby("Product")["Quantity"]
            .sum()
            .sort_values(ascending=False)
        )

    else:

        product_quantity = pd.Series(
            dtype="float64"
        )

    # ========================================================
    # TOP CUSTOMER
    # ========================================================

    if (
        "Customer Name" in df.columns
        and "Net Sales" in df.columns
    ):

        customer_sales = (
            df.groupby("Customer Name")["Net Sales"]
            .sum()
            .sort_values(ascending=False)
        )

        top_customer = customer_sales.index[0]

    else:

        customer_sales = pd.Series(
            dtype="float64"
        )

        top_customer = "N/A"

    # ========================================================
    # MONTHLY SALES
    # ========================================================

    if (
        "Invoice Date" in df.columns
        and "Net Sales" in df.columns
    ):

        monthly_sales = (
            df.groupby(
                df["Invoice Date"].dt.to_period("M")
            )["Net Sales"]
            .sum()
            .sort_index()
        )

    else:

        monthly_sales = pd.Series(
            dtype="float64"
        )

    # ========================================================
    # TOP PRODUCT
    # ========================================================

    if len(product_sales) > 0:

        top_product = product_sales.index[0]

        top_product_sales = product_sales.iloc[0]

    else:

        top_product = "N/A"

        top_product_sales = 0

    # ========================================================
    # CONTEXT
    # ========================================================

    context = f"""
============================================================
SMART SALES ANALYZER PRO v3
BUSINESS INTELLIGENCE CONTEXT
============================================================

BUSINESS SUMMARY
------------------------------------------------------------

Total Sales:
₹{kpis["Total Sales"]:,.2f}

Total Profit:
₹{kpis["Total Profit"]:,.2f}

Profit Margin:
{kpis["Profit Margin %"]}%

Total Orders:
{kpis["Total Orders"]}

Quantity Sold:
{kpis["Quantity Sold"]}

Average Order Value:
₹{kpis["Average Order Value"]:,.2f}


BEST PERFORMERS
------------------------------------------------------------

Best Region:
{kpis["Best Region"]}

Best Brand:
{kpis["Best Brand"]}

Best Product:
{kpis["Best Product"]}

Top Customer:
{top_customer}


TOP PRODUCT
------------------------------------------------------------

Product:
{top_product}

Product Sales:
₹{top_product_sales:,.2f}


SALES BY REGION
------------------------------------------------------------

{region_sales.to_string()}


SALES BY BRAND
------------------------------------------------------------

{brand_sales.head(10).to_string()}


SALES BY CATEGORY
------------------------------------------------------------

{category_sales.to_string()}


TOP PRODUCTS BY SALES
------------------------------------------------------------

{product_sales.head(20).to_string()}


TOP PRODUCTS BY PROFIT
------------------------------------------------------------

{product_profit.head(20).to_string()}


TOP PRODUCTS BY QUANTITY
------------------------------------------------------------

{product_quantity.head(20).to_string()}


TOP CUSTOMERS BY SALES
------------------------------------------------------------

{customer_sales.head(20).to_string()}


MONTHLY SALES
------------------------------------------------------------

{monthly_sales.to_string()}


IMPORTANT AI INSTRUCTION
------------------------------------------------------------

When the user asks about PRODUCT, use the
"TOP PRODUCTS BY SALES", "TOP PRODUCTS BY PROFIT",
or "TOP PRODUCTS BY QUANTITY" sections.

Do NOT substitute Brand or Category when the question
specifically asks for Product.

For example:

User:
"Which product has the highest sales?"

Answer using:
TOP PRODUCTS BY SALES

User:
"Which product generated the highest profit?"

Answer using:
TOP PRODUCTS BY PROFIT

User:
"Which product sold the most units?"

Answer using:
TOP PRODUCTS BY QUANTITY

Always distinguish:

Product ≠ Brand ≠ Category.

Use the exact product names and numerical values
provided in this business context.
"""

    return context