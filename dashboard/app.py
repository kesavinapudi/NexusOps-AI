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

elif page == "Demand Forecasting":

    st.caption("Product: FOODS_3_586 | Store: CA_3")

    results = pd.read_csv(
        ROOT / "data" / "forecast_results.csv"
    )

    future = pd.read_csv(
        ROOT / "data" / "future_forecast.csv"
    )

    mae = (
        results["actual_sales"]
        - results["predicted_sales"]
    ).abs().mean()

    baseline_mae = (
        results["actual_sales"]
        - results["baseline_sales"]
    ).abs().mean()

    improvement = (
        (baseline_mae - mae) / baseline_mae
    ) * 100

    c1, c2, c3 = st.columns(3)

    c1.metric("Model MAE", f"{mae:.2f}")
    c2.metric("Baseline MAE", f"{baseline_mae:.2f}")
    c3.metric("Error Reduction", f"{improvement:.2f}%")

    fig = px.line(
        results,
        x="wm_yr_wk",
        y=[
            "actual_sales",
            "predicted_sales",
            "baseline_sales"
        ],
        title="Actual vs Predicted Sales"
    )

    fig.update_xaxes(type="category")
    st.plotly_chart(fig, width="stretch")
    import joblib

    model = joblib.load(
        ROOT / "models" / "demand_forecast.pkl"
    )

    importance = pd.DataFrame({
        "feature": model.feature_names_in_,
        "importance": model.feature_importances_
    })

    importance = importance.sort_values(
        "importance", ascending=False
    )

    st.subheader("Model Feature Importance")

    fig = px.bar(
        importance,
        x="importance",
        y="feature",
        orientation="h",
        color="importance",
        color_continuous_scale="Blues",
        title="Factors Influencing Demand Predictions"
    )

    fig.update_yaxes(autorange="reversed")
    st.plotly_chart(fig, width="stretch")

    st.caption(
        "Feature importance indicates model reliance, "
        "not causal relationships."
    )
    st.subheader("Forecasting Model Comparison")

    comparison = pd.read_csv(
        ROOT / "data" / "model_comparison.csv"
    )

    best = comparison.sort_values("MAE").iloc[0]

    st.metric(
        "Best Model on Test Data",
        best["model"]
    )

    fig = px.bar(
        comparison,
        x="model",
        y="MAE",
        color="model",
        text="MAE",
        title="Forecasting Model Accuracy Comparison"
    )

    fig.update_layout(showlegend=False)

    st.plotly_chart(fig, width="stretch")

    st.dataframe(comparison, width="stretch")

    st.caption(
        "Lower MAE and RMSE indicate better performance. "
        "Additional validation is required before "
        "selecting the final forecasting model."
    )
    st.subheader("Four-Week Demand Forecast")

    st.metric(
        "Total Predicted Demand",
        f"{future['predicted_units'].sum():,} units"
    )

    fig = px.bar(
        future,
        x="forecast_week",
        y="predicted_units",
        text="predicted_units",
        title="Predicted Weekly Demand"
    )

    st.plotly_chart(fig, width="stretch")

    st.dataframe(future, width="stretch")

    st.caption(
        "Experimental forecast following the last "
        "complete historical week. Multi-week "
        "accuracy has not yet been validated."
    )

elif page == "Inventory Optimization":

    import math
    from statistics import NormalDist

    st.caption("Product: FOODS_3_586 | Store: CA_3")
    st.warning("Inventory and supplier inputs are simulated.")

    history = pd.read_csv(
        ROOT / "data" / "forecasting_data.csv"
    ).iloc[1:-1]

    forecast = pd.read_csv(
        ROOT / "data" / "future_forecast.csv"
    )

    demand = forecast["predicted_units"].mean()
    demand_std = history["units_sold"].std()

    c1, c2, c3 = st.columns(3)

    stock = c1.number_input(
        "Current Inventory", min_value=0, value=600
    )

    lead = c2.slider(
        "Lead Time (Weeks)", 1, 4, 2
    )

    service = c3.slider(
        "Target Service Level (%)", 90, 99, 95
    )

    z = NormalDist().inv_cdf(service / 100)

    safety = math.ceil(
        z * demand_std * math.sqrt(lead)
    )

    reorder = math.ceil(demand * lead + safety)

    c1, c2, c3 = st.columns(3)

    c1.metric("Weekly Demand", f"{demand:.2f}")
    c2.metric("Safety Stock", f"{safety:,}")
    c3.metric("Reorder Point", f"{reorder:,}")

    if stock <= reorder:
        st.error("Recommendation: REORDER NOW")
    else:
        st.success("Recommendation: MONITOR INVENTORY")

    st.caption(
        "Assumes fixed lead time, independent demand "
        "and no outstanding orders or backorders."
    )

    st.divider()
    st.subheader("Economic Order Quantity Calculator")

    c1, c2, c3 = st.columns(3)

    ordering_cost = c1.number_input(
        "Ordering Cost ($)",
        min_value=1.0,
        value=50.0
    )

    holding_cost = c2.number_input(
        "Annual Holding Cost per Unit ($)",
        min_value=0.01,
        value=2.0
    )

    unit_cost = c3.number_input(
        "Purchase Cost per Unit ($)",
        min_value=0.01,
        value=1.20
    )

    annual_demand = demand * 52

    eoq = math.ceil(
        math.sqrt(
            2 * annual_demand * ordering_cost
            / holding_cost
        )
    )

    annual_cost = (
        annual_demand / eoq * ordering_cost
        + eoq / 2 * holding_cost
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Optimal Order Quantity", f"{eoq:,}")
    c2.metric("Annual Relevant Cost", f"${annual_cost:,.2f}")
    c3.metric("Purchase Cost per Order", f"${eoq * unit_cost:,.2f}")

    st.caption(
        "Simulated costs and annualized forecast demand. "
        "Annual relevant cost excludes purchasing "
        "and safety stock holding costs."
    )

    st.divider()
    st.subheader("Inventory Cost Analysis")

    import numpy as np

    quantities = np.linspace(
        max(1, eoq / 4), eoq * 3, 281
    )

    costs = pd.DataFrame({
        "Order Quantity": quantities
    })

    costs["Ordering Cost"] = (
        annual_demand / quantities * ordering_cost
    )

    costs["Holding Cost"] = (
        quantities / 2 * holding_cost
    )

    costs["Total Cost"] = (
        costs["Ordering Cost"]
        + costs["Holding Cost"]
    )

    fig = px.line(
        costs,
        x="Order Quantity",
        y=[
            "Ordering Cost",
            "Holding Cost",
            "Total Cost"
        ],
        title="Annual Inventory Cost Optimization"
    )

    fig.add_vline(
        x=eoq,
        line_dash="dash",
        annotation_text=f"EOQ: {eoq:,}"
    )

    fig.update_layout(
        yaxis_title="Annual Cost ($)"
    )

    st.plotly_chart(fig, width="stretch")

    st.caption(
        "Cost curves update automatically when "
        "the simulated cost inputs change."
    )


    st.divider()
    st.subheader("Stockout Risk Simulation")

    rng = np.random.default_rng(42)

    simulated_demand = rng.normal(
        loc=demand * lead,
        scale=demand_std * math.sqrt(lead),
        size=10000
    )

    simulated_demand = np.maximum(
        simulated_demand, 0
    )

    risk = np.mean(
        simulated_demand > stock
    ) * 100

    shortage = np.maximum(
        simulated_demand - stock, 0
    ).mean()

    c1, c2, c3 = st.columns(3)

    c1.metric("Simulations", "10,000")
    c2.metric("Stockout Risk", f"{risk:.2f}%")
    c3.metric("Expected Shortage", f"{shortage:.2f}")

    fig = px.histogram(
        x=simulated_demand,
        nbins=50,
        title="Simulated Lead-Time Demand",
        labels={"x": "Demand (Units)"}
    )

    fig.add_vline(
        x= stock,
        line_dash="dash",
        annotation_text="Current Inventory"
    )

    st.plotly_chart(fig, width="stretch")

    st.caption(
        "Monte Carlo simulation assuming normally "
        "distributed demand and fixed lead time."
    )

    st.divider()
    st.subheader("Inventory Risk Comparison")

    stock_levels = np.unique(
        np.array([600, 800, 1000, reorder, 1400, stock])
    )

    risk_data = pd.DataFrame({
        "Inventory": stock_levels,
        "Stockout Risk (%)": [
            np.mean(simulated_demand > level) * 100
            for level in stock_levels
        ],
        "Expected Shortage": [
            np.maximum(
                simulated_demand - level, 0
            ).mean()
            for level in stock_levels
        ]
    })

    fig = px.bar(
        risk_data,
        x="Inventory",
        y="Stockout Risk (%)",
        color="Stockout Risk (%)",
        color_continuous_scale="RdYlGn_r",
        title="Stockout Risk by Inventory Level"
    )

    fig.add_hline(
        y=100-service,
        line_dash="dash",
        annotation_text="Target Risk"
    )

    st.plotly_chart(fig, width="stretch")

    st.dataframe(
        risk_data.round(2),
        width="stretch",
        hide_index=True
    )

    st.caption(
        "Risk estimates are based on simulated demand, "
        "not actual inventory records."
    )

    st.divider()
    st.subheader("Inventory Decision Report")

    report = pd.DataFrame([{
        "Product": "FOODS_3_586",
        "Store": "CA_3",
        "Current Stock": stock,
        "Weekly Demand": round(demand, 2),
        "Lead Time": lead,
        "Target Service Level": service,
        "Safety Stock": safety,
        "Reorder Point": reorder,
        "Recommended Order Quantity": eoq,
        "Stockout Risk (%)": round(risk, 2),
        "Expected Shortage": round(shortage, 2),
        "Annual Relevant Cost": round(annual_cost, 2),
        "Recommendation": (
            "REORDER NOW" if stock <= reorder
            else "MONITOR INVENTORY"
        ),
        "Data Type": "Simulated inventory scenario"
    }])

    st.dataframe(
        report,
        width="stretch",
        hide_index=True
    )

    st.download_button(
        "Download Inventory Decision Report",
        data=report.to_csv(index=False),
        file_name="inventory_decision_report.csv",
        mime="text/csv"
    )

elif page == "AI Business Copilot":
    import importlib
    import sys
    from urllib.error import URLError

    src = str(ROOT / "src")
    if src not in sys.path:
        sys.path.insert(0, src)

    copilot = importlib.import_module("21_business_copilot")
    st.caption("Historical M5 sales • Units sold across all recorded weeks")
    mode = st.radio(
        "Select analysis mode",
        ["Verified SQL Analytics", "Local AI Analysis"],
        horizontal=True, key="copilot_mode"
    )
    with st.form("business_copilot_form"):
        question = st.text_input(
            "Ask a business question",
            placeholder="Which store has the highest sales volume?",
            max_chars=2000
        ).strip()
        submitted = st.form_submit_button("Ask Copilot", type="primary")

    if submitted:
        if not question:
            st.warning("Please enter a question.")
        elif mode == "Verified SQL Analytics":
            st.subheader("SQL results")
            st.write(copilot.business_copilot(question))
        else:
            stores = query("""
                SELECT store_id AS Store, SUM(total_units) AS Units
                FROM sales_summary GROUP BY store_id
                ORDER BY Units DESC, store_id
            """)
            categories = query("""
                SELECT cat_id AS Category, SUM(total_units) AS Units
                FROM sales_summary GROUP BY cat_id
                ORDER BY Units DESC, cat_id
            """)
            if stores.empty or categories.empty:
                st.warning("No sales records found. Check the data pipeline.")
            else:
                total = int(stores["Units"].sum())
                top = stores.iloc[0]
                st.subheader("Verified SQL results")
                a, b, c = st.columns(3)
                a.metric("Total units sold", f"{total:,}")
                b.metric("Top store by units", str(top["Store"]))
                c.metric("Top store units", f"{int(top['Units']):,}")
                with st.expander("View store and category totals"):
                    st.dataframe(stores, hide_index=True, width="stretch")
                    st.caption("Category totals cover all stores combined.")
                    st.dataframe(categories, hide_index=True, width="stretch")

                prompt = f"""
You are a retail analyst. Answer the question using only these historical facts.
All-store units: {total}
Store totals in units:
{stores.to_csv(index=False)}
Category totals in units across ALL stores combined:
{categories.to_csv(index=False)}
These are separate totals. Never infer a store's category mix, growth,
profit, causes, stock levels, or trends. If the question requires missing
data, say what is missing. Do not invent numbers. If recommendations are
requested, give up to three short actions to investigate, clearly labeled
as suggestions. Keep the answer under 100 words. Use Markdown.
Question: {question}
"""
                try:
                    model = importlib.import_module("22_local_ai")
                    with st.spinner("Analyzing sales with Qwen 2.5..."):
                        answer = model.ask_ai(prompt).strip()
                    if not answer:
                        raise ValueError("Empty model output")
                except (URLError, OSError, ValueError, KeyError, TypeError,
                        AttributeError, ImportError):
                    st.warning("Local AI unavailable or invalid response. "
                               "The SQL results above are still available.")
                else:
                    st.subheader("AI interpretation")
                    st.caption("Generated by Qwen 2.5 via Ollama. Check claims "
                               "against the SQL results before acting.")
                    st.markdown(answer)

    with st.expander("Example questions"):
        st.markdown("""
- Which is the best store?
- What are the total sales?
- Which category sells the most units?
- Compare sales across stores.
- What is the top product? (SQL mode)
""")
