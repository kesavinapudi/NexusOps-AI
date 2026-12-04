import plotly.express as px
import streamlit as st
import sqlite3
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "nexusops.db"

st.set_page_config(
    page_title="NexusOps AI",
    page_icon="📊",
    layout="wide"
)

@st.cache_data
def query(sql):
    with sqlite3.connect(DB) as conn:
        return pd.read_sql_query(sql, conn)

st.title("NexusOps AI")
st.subheader("Retail & Supply Chain Intelligence")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "Executive Overview",
        "Sales Analytics",
        "Product Intelligence",
        "Store Performance",
        "Demand Forecasting",
        "Inventory Optimization",
        "AI Business Copilot",
        "Data Quality"
    ]
)

st.header(page)

if page == "Executive Overview":

    kpi = query("""
        SELECT
            SUM(total_units) AS units,
            COUNT(DISTINCT item_id) AS products,
            COUNT(DISTINCT store_id) AS stores,
            COUNT(DISTINCT state_id) AS states
        FROM sales_summary
    """).iloc[0]

    revenue = query(
        (ROOT / "sql" / "06_total_revenue.sql").read_text()
    ).iloc[0]["total_revenue"]

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("Estimated Revenue", f"${revenue/1e6:.2f}M")
    c2.metric("Units Sold", f"{kpi['units']/1e6:.2f}M")
    c3.metric("Products", f"{kpi['products']:,}")
    c4.metric("Stores", int(kpi["stores"]))
    c5.metric("States", int(kpi["states"]))

    st.divider()
    category = query(
        (ROOT / "sql" / "07_category_revenue.sql").read_text()
    )

    states = query(
        (ROOT / "sql" / "09_state_revenue.sql").read_text()
    )

    left, right = st.columns(2)

    with left:
        fig = px.bar(
            category,
            x="category",
            y="total_revenue",
            color="category",
            title="Revenue by Product Category",
            template="plotly_white"
        )

        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, width="stretch")

    with right:
        fig = px.pie(
            states,
            names="state",
            values="total_revenue",
            title="Revenue by State",
            hole=0.45
        )

        st.plotly_chart(fig, width="stretch")
    st.caption("Historical M5 retail data | 2011–2016")
elif page == "Sales Analytics":

    category = query(
        (ROOT / "sql" / "07_category_revenue.sql").read_text()
    )

    selected = st.multiselect(
        "Select Product Categories",
        category["category"].tolist(),
        default=category["category"].tolist()
    )

    filtered = category[
        category["category"].isin(selected)
    ]

    c1, c2 = st.columns(2)

    c1.metric(
        "Estimated Revenue",
        f"${filtered['total_revenue'].sum():,.2f}"
    )

    c2.metric(
        "Units Sold",
        f"{filtered['total_units'].sum():,}"
    )

    fig = px.bar(
        filtered,
        x="category",
        y="total_revenue",
        color="category",
        title="Category Revenue Comparison"
    )

    st.plotly_chart(fig, width="stretch")
    st.subheader("Monthly Sales Trends")

    @st.cache_data
    def monthly_sales():
        sales = pd.read_csv(
            ROOT / "data" / "sales_train_evaluation.csv"
        )

        calendar = query("SELECT d, date FROM calendar")

        days = sales.filter(regex=r"^d_\d+$")

        monthly = days.sum().reset_index()
        monthly.columns = ["d", "units_sold"]

        monthly = monthly.merge(calendar, on="d")
        monthly["date"] = pd.to_datetime(monthly["date"])

        monthly = monthly.groupby(
            pd.Grouper(key="date", freq="MS")
        )["units_sold"].sum().reset_index()

        return monthly

    trends = monthly_sales()

    fig = px.line(
        trends,
        x="date",
        y="units_sold",
        title="Overall Monthly Sales Trend",
        markers=True
    )

    fig.update_xaxes(rangeslider_visible=True)

    st.plotly_chart(fig, width="stretch")

    st.caption(
        "All categories combined. First and last months "
        "contain partial sales periods."
    )
    st.subheader("Sales Performance Data")
    st.dataframe(filtered, width="stretch")

    st.download_button(
        "Download Sales Report",
        filtered.to_csv(index=False),
        file_name="sales_report.csv",
        mime="text/csv"
    )
elif page == "Product Intelligence":

    products = query(
        (ROOT / "sql" / "10_top_revenue_products.sql").read_text()
    )

    top_n = st.slider(
        "Number of Products",
        min_value=1,
        max_value=10,
        value=10
    )

    filtered = products.head(top_n)

    c1, c2 = st.columns(2)

    c1.metric(
        "Highest Revenue Product",
        products.iloc[0]["item_id"]
    )

    c2.metric(
        "Highest Product Revenue",
        f"${products.iloc[0]['total_revenue']:,.2f}"
    )

    fig = px.bar(
        filtered,
        x="total_revenue",
        y="item_id",
        orientation="h",
        color="total_revenue",
        color_continuous_scale="Blues",
        title="Top Products by Estimated Revenue"
    )

    fig.update_yaxes(autorange="reversed")

    st.plotly_chart(fig, width="stretch")

    st.subheader("Product Performance Rankings")
    st.dataframe(filtered, width="stretch")

    st.download_button(
        "Download Product Report",
        filtered.to_csv(index=False),
        file_name="product_report.csv",
        mime="text/csv"
    )
elif page == "Store Performance":

    stores = query(
        (ROOT / "sql" / "08_store_revenue.sql").read_text()
    )

    stores["state"] = stores["store_id"].str[:2]

    selected = st.selectbox(
        "Select Region",
        ["All States", "CA", "TX", "WI"]
    )

    filtered = stores.copy()

    if selected != "All States":
        filtered = stores[stores["state"] == selected]

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Estimated Revenue",
        f"${filtered['total_revenue'].sum():,.2f}"
    )

    c2.metric(
        "Units Sold",
        f"{filtered['total_units'].sum():,}"
    )

    c3.metric("Total Stores", len(filtered))

    fig = px.bar(
        filtered,
        x="store_id",
        y="total_revenue",
        color="state",
        title="Store Revenue Comparison"
    )

    st.plotly_chart(fig, width="stretch")

    st.subheader("Store Performance Details")
    st.dataframe(filtered, width="stretch")

    st.download_button(
        "Download Store Report",
        filtered.to_csv(index=False),
        file_name="store_report.csv",
        mime="text/csv"
    )

elif page == "Data Quality":

    validation = query(
        (ROOT / "sql" / "05_price_validation.sql").read_text()
    ).iloc[0]

    total = int(validation["total_sales_records"])
    missing = int(validation["missing_price_records"])
    critical = int(validation["missing_prices_with_sales"])

    c1, c2, c3 = st.columns(3)

    c1.metric("Weekly Records", f"{total:,}")
    c2.metric("Missing Prices", f"{missing:,}")
    c3.metric("Critical Pricing Issues", critical)

    if critical == 0:
        st.success("All positive sales have matching prices.")
    else:
        st.error("Missing prices require investigation.")

    st.subheader("Sales Reconciliation")

    daily = query("""
        SELECT SUM(total_units) AS units
        FROM sales_summary
    """).iloc[0]["units"]

    weekly = query("""
        SELECT SUM(units_sold) AS units
        FROM weekly_sales
    """).iloc[0]["units"]

    c1, c2, c3 = st.columns(3)

    c1.metric("Original Units", f"{daily:,}")
    c2.metric("Transformed Units", f"{weekly:,}")
    c3.metric("Difference", f"{daily-weekly:,}")

    if daily == weekly:
        st.success("Sales reconciliation passed.")
    else:
        st.error("Sales reconciliation failed.")

    st.caption(
        "Missing prices for zero-sales weeks "
        "are not treated as critical errors."
    )

else:
    st.info("Module under development.")
