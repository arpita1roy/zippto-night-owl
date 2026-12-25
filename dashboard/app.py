
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Zippto Night Owl | Business Dashboard",
    page_icon="🌙",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR.parent / "data" / "cleaned"

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():

    orders = pd.read_csv(
        DATA_DIR / "dashboard_orders.csv.gz",
        compression="gzip"
    )

    experiment = pd.read_csv(
        DATA_DIR / "experiment_margin.csv"
    )

    weekly_experiment = pd.read_csv(
        DATA_DIR / "weekly_experiment.csv"
    )

    orders["created_at_ist"] = pd.to_datetime(
        orders["created_at_ist"]
    )

    orders["week_start"] = pd.to_datetime(
        orders["week_start"]
    )

    orders["order_hour"] = pd.to_numeric(
        orders["order_hour"]
    )

    orders["gmv"] = pd.to_numeric(orders["gmv"])
    orders["net_gmv"] = pd.to_numeric(orders["net_gmv"])
    orders["contribution_margin"] = pd.to_numeric(
        orders["contribution_margin"]
    )

    orders["on_time_flag"] = (
        orders["is_on_time"].astype(bool).astype(int)
    )

    weekly_experiment["week_start"] = pd.to_datetime(
        weekly_experiment["week_start"]
    )

    return orders, experiment, weekly_experiment


try:
    orders, experiment, weekly_experiment = load_data()
except Exception as e:
    st.error(f"Unable to load dashboard data: {e}")
    st.stop()

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🌙 Zippto Night Owl")
st.subheader("Night Operations & Unit Economics Dashboard")

st.caption(
    "Business performance analysis | Launch period: "
    "28 September 2026 onwards | All timestamps in IST"
)

st.divider()

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("Dashboard Filters")

cities = ["All"] + sorted(orders["city"].dropna().unique().tolist())

selected_city = st.sidebar.selectbox(
    "Select City",
    cities
)

weeks = sorted(
    orders["week_start"].dropna().unique()
)

week_options = ["All"] + [
    pd.Timestamp(w).strftime("%Y-%m-%d") for w in weeks
]

selected_week = st.sidebar.selectbox(
    "Select Week",
    week_options
)

hour_bands = ["All"] + sorted(
    orders["hour_band"].dropna().unique().tolist()
)

selected_band = st.sidebar.selectbox(
    "Select Hour Band",
    hour_bands
)

groups = ["All"] + sorted(
    orders["experiment_group"].dropna().unique().tolist()
)

selected_group = st.sidebar.selectbox(
    "Select Experiment Group",
    groups
)

st.sidebar.divider()
st.sidebar.caption(
    "Filters apply to the delivered-order analysis. "
    "The experiment ITT comparison below uses all assigned users."
)

# --------------------------------------------------
# APPLY FILTERS
# --------------------------------------------------

filtered = orders.copy()

if selected_city != "All":
    filtered = filtered[
        filtered["city"] == selected_city
    ]

if selected_week != "All":
    filtered = filtered[
        filtered["week_start"].dt.strftime("%Y-%m-%d")
        == selected_week
    ]

if selected_band != "All":
    filtered = filtered[
        filtered["hour_band"] == selected_band
    ]

if selected_group != "All":
    filtered = filtered[
        filtered["experiment_group"] == selected_group
    ]

if filtered.empty:
    st.warning("No orders found for the selected filters.")
    st.stop()

# --------------------------------------------------
# KPI CALCULATIONS
# --------------------------------------------------

total_orders = filtered["order_id"].nunique()
total_gmv = filtered["gmv"].sum()
net_gmv = filtered["net_gmv"].sum()

aov = (
    filtered["gmv"].sum() / total_orders
    if total_orders else 0
)

total_cm = filtered["contribution_margin"].sum()

cm_per_order = (
    total_cm / total_orders if total_orders else 0
)

on_time_pct = filtered["on_time_flag"].mean() * 100

customer_frequency = (
    filtered.groupby("customer_id")["order_id"].nunique()
)

repeat_rate = (
    (customer_frequency >= 2).sum()
    / len(customer_frequency) * 100
    if len(customer_frequency) else 0
)

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

st.header("Business Performance Overview")

k1, k2, k3, k4, k5 = st.columns(5)

k1.metric(
    "Delivered Orders",
    f"{total_orders:,}"
)

k2.metric(
    "Net GMV",
    f"₹{net_gmv / 10000000:.2f} Cr"
)

k3.metric(
    "Average Order Value",
    f"₹{aov:,.2f}"
)

k4.metric(
    "CM per Delivered Order",
    f"₹{cm_per_order:,.2f}"
)

k5.metric(
    "On-Time Delivery",
    f"{on_time_pct:.2f}%"
)

st.caption(
    f"Repeat customer rate within current selection: {repeat_rate:.2f}%"
)

st.divider()

# --------------------------------------------------
# HOURLY DEMAND
# --------------------------------------------------

st.header("Hourly Demand Analysis")

hourly = (
    filtered.groupby("order_hour")
    .agg(
        delivered_orders=("order_id", "nunique"),
        contribution_margin=("contribution_margin", "mean")
    )
    .reindex(range(24), fill_value=0)
    .rename_axis("order_hour")
    .reset_index()
)

fig_hourly = px.bar(
    hourly,
    x="order_hour",
    y="delivered_orders",
    title="Delivered Orders by Hour (IST)",
    labels={
        "order_hour": "Hour of Day",
        "delivered_orders": "Delivered Orders"
    }
)

fig_hourly.update_xaxes(
    tickmode="linear",
    tick0=0,
    dtick=1
)

st.plotly_chart(
    fig_hourly,
    use_container_width=True
)

st.divider()

# --------------------------------------------------
# CITY PROFITABILITY
# --------------------------------------------------

st.header("City-wise Unit Economics")

city_band = (
    filtered.groupby(["city", "hour_band"])
    .agg(
        cm_per_order=("contribution_margin", "mean"),
        delivered_orders=("order_id", "nunique")
    )
    .reset_index()
)

fig_city = px.bar(
    city_band,
    x="city",
    y="cm_per_order",
    color="hour_band",
    barmode="group",
    title="Contribution Margin per Delivered Order",
    labels={
        "city": "City",
        "cm_per_order": "Contribution Margin (₹)",
        "hour_band": "Hour Band"
    },
    hover_data=["delivered_orders"]
)

fig_city.add_hline(y=0, line_dash="dash")

st.plotly_chart(
    fig_city,
    use_container_width=True
)

st.divider()

# --------------------------------------------------
# WEEKLY DEMAND TREND
# --------------------------------------------------

st.header("Weekly Performance Trend")

weekly = (
    filtered.groupby(["week_start", "hour_band"])
    .agg(
        delivered_orders=("order_id", "nunique"),
        net_gmv=("net_gmv", "sum"),
        cm_per_order=("contribution_margin", "mean")
    )
    .reset_index()
)

fig_weekly = px.line(
    weekly,
    x="week_start",
    y="delivered_orders",
    color="hour_band",
    markers=True,
    title="Weekly Delivered Orders: Day vs Night",
    labels={
        "week_start": "Week Starting",
        "delivered_orders": "Delivered Orders",
        "hour_band": "Hour Band"
    }
)

fig_weekly.update_xaxes(
    tickmode="linear",
    tick0="2026-09-28",
    dtick=7 * 24 * 60 * 60 * 1000,
    tickformat="%d %b"
)

st.plotly_chart(
    fig_weekly,
    use_container_width=True
)

# --------------------------------------------------
# EXPERIMENT PROFITABILITY
# --------------------------------------------------

st.divider()
st.header("Experiment Profitability")

exp_summary = (
    experiment.groupby("experiment_group")
    .agg(
        assigned_users=("customer_id", "nunique"),
        total_cm=("fully_allocated_cm", "sum"),
        cm_per_user=("fully_allocated_cm", "mean")
    )
    .reset_index()
)

fig_exp = px.bar(
    exp_summary,
    x="experiment_group",
    y="cm_per_user",
    text_auto=".2f",
    title="Fully Allocated Contribution Margin per Assigned User",
    labels={
        "experiment_group": "Experiment Group",
        "cm_per_user": "Contribution Margin per User (₹)"
    }
)

st.plotly_chart(
    fig_exp,
    use_container_width=True
)

st.dataframe(
    exp_summary,
    use_container_width=True,
    hide_index=True
)

# --------------------------------------------------
# WEEKLY EXPERIMENT RESPONSE
# --------------------------------------------------

st.subheader("Weekly Night Orders per Assigned User")

fig_experiment = px.line(
    weekly_experiment,
    x="week_start",
    y="orders_per_assigned_user",
    color="experiment_group",
    markers=True,
    title="Weekly Experiment Response",
    labels={
        "week_start": "Week Starting",
        "orders_per_assigned_user": "Night Orders per Assigned User",
        "experiment_group": "Experiment Group"
    }
)

fig_experiment.update_xaxes(
    tickmode="linear",
    tick0="2026-09-28",
    dtick=7 * 24 * 60 * 60 * 1000,
    tickformat="%d %b"
)

st.plotly_chart(
    fig_experiment,
    use_container_width=True
)

# --------------------------------------------------
# ORDER EXPLORER
# --------------------------------------------------

st.divider()
st.header("Detailed Order Explorer")

display_columns = [
    "order_id",
    "customer_id",
    "city",
    "created_at_ist",
    "order_hour",
    "hour_band",
    "experiment_group",
    "gmv",
    "net_gmv",
    "refund_amount",
    "contribution_margin",
    "is_on_time"
]

# Search by order ID
search_order = st.text_input(
    "Search by Order ID"
)

explorer = filtered.copy()

if search_order:
    explorer = explorer[
        explorer["order_id"].str.contains(
            search_order,
            case=False,
            na=False
        )
    ]

st.dataframe(
    explorer[display_columns].sort_values(
        "created_at_ist",
        ascending=False
    ),
    use_container_width=True,
    hide_index=True
)

st.caption(
    f"Showing {len(explorer):,} matching orders."
)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Zippto Night Owl | Data Analyst Round 2 Project | "
    "Analysis period: 28 Sep 2026 – 22 Nov 2026 | "
    "Currency: INR"
)
