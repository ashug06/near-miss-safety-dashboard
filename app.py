# app.py
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import json

st.set_page_config(
    layout="wide",
    page_title="Near Miss Safety Intelligence Dashboard",
    page_icon="🦺"
)
# ---------- UI Styling ----------
st.markdown(
    """
    <style>
    .main {
        padding-top: 1.5rem;
    }
    h1 {
        font-size: 2.6rem;
        margin-bottom: 0.2rem;
    }
    h2 {
        margin-top: 2rem;
    }
    .metric-card {
        background-color: #111827;
        padding: 1.2rem;
        border-radius: 12px;
        border: 1px solid #1f2937;
        text-align: center;
    }
    .metric-label {
        color: #9ca3af;
        font-size: 0.9rem;
    }
    .metric-value {
        font-size: 1.6rem;
        font-weight: 600;
        color: #f9fafb;
    }
    .insight-box {
        background-color: #020617;
        padding: 1rem 1.2rem;
        border-left: 4px solid #22c55e;
        border-radius: 8px;
        margin-bottom: 1.5rem;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------- Helpers ----------
@st.cache_data
def load_data(path="db.dashboard_incidents.json"):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        st.error(f"Could not load JSON file from {path}: {e}")
        return pd.DataFrame()

    df = pd.json_normalize(data)

    # Expected columns (handle missing safely)
    expected_cols = [
        "incident_number", "incident_date", "createdAt", "lastUpdated",
        "action_cause", "primary_category", "region", "severity_level",
        "job", "location", "gbu", "behavior_type", "craft_code",
        "company_type"
    ]

    for col in expected_cols:
        if col not in df.columns:
            df[col] = np.nan

    # Convert epoch milliseconds to datetime
    for col in ["incident_date", "createdAt", "lastUpdated"]:
        df[col] = pd.to_datetime(df[col], unit="ms", errors="coerce")

    # Derived fields
    df["date"] = df["incident_date"].dt.date
    df["month_year"] = df["incident_date"].dt.to_period("M").astype(str)
    df["year"] = df["incident_date"].dt.year

    # Clean empty strings
    df = df.replace({"": np.nan, " ": np.nan})

    return df


# ---------- Load ----------
st.title("Interactive Dashboard — Near Miss / Incident Data")
st.caption("Built for MULTIPLIED AI Hiring Challenge 2026 — Ashutosh")

df = load_data()

if df.empty:
    st.stop()

# ---------- Sidebar filters ----------
st.sidebar.header("Filters")

regions = sorted(df["region"].dropna().unique())
selected_regions = st.sidebar.multiselect("Region", regions)

gbus = sorted(df["gbu"].dropna().unique())
selected_gbu = st.sidebar.multiselect("GBU", gbus)

years = sorted(df["year"].dropna().unique())
selected_year = st.sidebar.selectbox(
    "Year",
    ["All"] + [int(y) for y in years]
)

severity_levels = sorted(df["severity_level"].dropna().unique())
selected_severity = st.sidebar.multiselect(
    "Severity Level", severity_levels
)

search_text = st.sidebar.text_input("Search Job / Location")

# ---------- Apply filters ----------
df_filtered = df.copy()

if selected_regions:
    df_filtered = df_filtered[df_filtered["region"].isin(selected_regions)]

if selected_gbu:
    df_filtered = df_filtered[df_filtered["gbu"].isin(selected_gbu)]

if selected_year != "All":
    df_filtered = df_filtered[df_filtered["year"] == selected_year]

if selected_severity:
    df_filtered = df_filtered[df_filtered["severity_level"].isin(selected_severity)]

if search_text:
    mask = (
        df_filtered["job"].fillna("").str.contains(search_text, case=False)
        | df_filtered["location"].fillna("").str.contains(search_text, case=False)
    )
    df_filtered = df_filtered[mask]

# ---------- KPIs ----------
# ---------- KPI Cards ----------
st.markdown("### 📊 Key Metrics")

k1, k2, k3, k4 = st.columns(4)

with k1:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">Total Records</div>
            <div class="metric-value">{len(df_filtered)}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

latest_incident = df_filtered["incident_date"].max()
latest_incident_str = (
    latest_incident.strftime("%Y-%m-%d")
    if pd.notna(latest_incident)
    else "N/A"
)

with k2:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">Latest Incident</div>
            <div class="metric-value">{latest_incident_str}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with k3:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">High Severity (≥3)</div>
            <div class="metric-value">
                {df_filtered[df_filtered["severity_level"] >= 3].shape[0]}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with k4:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">Unique Jobs</div>
            <div class="metric-value">{df_filtered["job"].nunique()}</div>
        </div>
        """,
        unsafe_allow_html=True
    )
# ---------- Auto Insights ----------
st.markdown("### 💡 Key Insights")

top_action = df_filtered["action_cause"].value_counts().idxmax()
dominant_sev = df_filtered["severity_level"].value_counts().idxmax()

st.markdown(
    f"""
    <div class="insight-box">
    • The most frequent near-miss cause is <b>{top_action}</b>, indicating a key focus area for safety interventions.<br>
    • Severity level <b>{dominant_sev}</b> dominates the dataset, suggesting most incidents were controlled before escalation.<br>
    • Incident trends and regional patterns can be used to prioritize targeted training and preventive measures.
    </div>
    """,
    unsafe_allow_html=True
)


# ---------- Charts ----------
def polish(fig):
    fig.update_layout(
        template="plotly_dark",
        margin=dict(l=40, r=20, t=40, b=40),
        height=420
    )
    return fig

# 1. Top Action Causes
st.markdown("## 🛠️ Top Action Causes")

action_counts = (
    df_filtered["action_cause"]
    .fillna("Unknown")
    .value_counts()
    .head(15)
    .reset_index()
)
action_counts.columns = ["Action Cause", "Count"]

fig1 = px.bar(
    action_counts,
    x="Count",
    y="Action Cause",
    orientation="h"
)
fig1 = polish(fig1)
st.plotly_chart(fig1, use_container_width=True)

# 2. Severity Distribution
st.subheader("Severity Distribution")
sev_counts = (
    df_filtered["severity_level"]
    .fillna("Unknown")
    .astype(str)
    .value_counts()
    .reset_index()
)
sev_counts.columns = ["Severity", "Count"]

fig2 = px.pie(
    sev_counts,
    names="Severity",
    values="Count",
    hole=0.4
)
fig1 = polish(fig2)
st.plotly_chart(fig2, use_container_width=True)

# 3. Incidents Over Time
st.subheader("Incidents Over Time")
time_series = (
    df_filtered.dropna(subset=["incident_date"])
    .groupby(pd.Grouper(key="incident_date", freq="M"))
    .size()
    .reset_index(name="Count")
)

fig3 = px.line(
    time_series,
    x="incident_date",
    y="Count",
    markers=True
)
fig1 = polish(fig3)
st.plotly_chart(fig3, use_container_width=True)

# 4. Region vs Category Heatmap
st.subheader("Region vs Primary Category")
pivot = pd.pivot_table(
    df_filtered,
    index="region",
    columns="primary_category",
    values="incident_number",
    aggfunc="count",
    fill_value=0
)

fig4 = px.imshow(
    pivot,
    aspect="auto",
    labels=dict(color="Count")
)
fig4 = polish(fig4)
st.plotly_chart(fig4, use_container_width=True)

# 5. Top Locations
st.subheader("Top Locations")
loc_counts = (
    df_filtered["location"]
    .fillna("Unknown")
    .value_counts()
    .head(15)
    .reset_index()
)
loc_counts.columns = ["Location", "Count"]

fig5 = px.bar(
    loc_counts,
    x="Count",
    y="Location",
    orientation="h"
)
fig5 = polish(fig5)
st.plotly_chart(fig5, use_container_width=True)

st.markdown("---")

# ---------- Data Table ----------
st.subheader("Filtered Data")
st.dataframe(df_filtered, height=350)

csv = df_filtered.to_csv(index=False)
st.download_button(
    "Download CSV",
    csv,
    file_name="near_miss_filtered.csv",
    mime="text/csv"
)

st.caption(
    "Assumptions: Epoch timestamps converted to datetime. "
    "Empty strings treated as missing values to ensure stability."
)
