import streamlit as st
import pandas as pd
import plotly.express as px

st.header("📈 Gas Consumption & Process Analytics")

# Load data
df = pd.read_csv("./data/dummy_gas_heat_treatment.csv")
df["Date"] = pd.to_datetime(df["Date"])
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.strftime("%b")
df["MonthNum"] = df["Date"].dt.month
df = df.sort_values(["Year", "MonthNum", "Date"])

# Sidebar filter
with st.sidebar:
    st.subheader("🔎 Filter Data")
    years = sorted(df["Year"].unique())
    selected_year = st.selectbox("Select Year", ["All"] + [str(y) for y in years])
    months = list(df["Month"].unique())
    selected_month = st.selectbox("Select Month", ["All"] + months)
    operators = ["All"] + sorted(df["Operator"].unique())
    selected_operator = st.selectbox("Select Operator", operators)
    steps = ["All"] + sorted(df["Process_Step"].unique())
    selected_step = st.selectbox("Select Process Step", steps)
    chart_type = st.radio("Chart Type", ["Bar", "Line", "Pie"])

# Filter data
filtered_df = df.copy()
if selected_year != "All":
    filtered_df = filtered_df[filtered_df["Year"] == int(selected_year)]
if selected_month != "All":
    filtered_df = filtered_df[filtered_df["Month"] == selected_month]
if selected_operator != "All":
    filtered_df = filtered_df[filtered_df["Operator"] == selected_operator]
if selected_step != "All":
    filtered_df = filtered_df[filtered_df["Process_Step"] == selected_step]

# --- Analytics Table ---
st.markdown("### 📋 Process Step Summary")
summary = (
    filtered_df["Process_Step"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
    .reset_index()
)
summary.columns = ["Process Step", "Percentage (%)"]
st.dataframe(summary, use_container_width=True)

# --- Visualization ---
st.markdown("### 📊 Visualization")
if chart_type == "Bar":
    bar_data = (
        filtered_df.groupby(["Process_Step", "Final_Result"])
        .size()
        .reset_index(name="Count")
    )
    fig = px.bar(
        bar_data,
        x="Process_Step",
        y="Count",
        color="Final_Result",
        barmode="group",
        title="Process Step Count by Final Result",
    )
elif chart_type == "Line":
    # Trend per month
    trend = (
        filtered_df.groupby(["Year", "Month", "Process_Step"])
        .agg({"Gas_Consumption_m3": "mean"})
        .reset_index()
    )
    fig = px.line(
        trend,
        x="Month",
        y="Gas_Consumption_m3",
        color="Process_Step",
        line_group="Year",
        markers=True,
        title="Monthly Average Gas Consumption by Process Step",
    )
elif chart_type == "Pie":
    pie_data = filtered_df["Process_Step"].value_counts().reset_index()
    pie_data.columns = ["Process Step", "Count"]
    fig = px.pie(
        pie_data,
        names="Process Step",
        values="Count",
        title="Process Step Distribution",
    )
else:
    fig = px.bar()

st.plotly_chart(fig, use_container_width=True)

# --- Efficiency Analysis ---
st.markdown("### ⚡ Efficiency Analysis")
eff_summary = (
    filtered_df.groupby("Process_Step")["Efficiency(%)"]
    .mean()
    .round(2)
    .reset_index()
    .sort_values("Efficiency(%)", ascending=False)
)
st.dataframe(eff_summary, use_container_width=True)

# --- Gas Consumption Analysis ---
st.markdown("### 🔥 Gas Consumption Analysis")
gas_summary = (
    filtered_df.groupby("Process_Step")["Gas_Consumption_m3"]
    .mean()
    .round(2)
    .reset_index()
    .sort_values("Gas_Consumption_m3", ascending=False)
)
st.dataframe(gas_summary, use_container_width=True)

# --- Final Result Analysis ---
st.markdown("### ✅ Final Result Analysis")
result_summary = (
    filtered_df.groupby(["Process_Step", "Final_Result"])
    .size()
    .reset_index(name="Count")
)
st.dataframe(result_summary, use_container_width=True)

# --- Insights & Recommendations ---
st.markdown("### 💡 Insights & Recommendations")
lowest_eff = eff_summary.iloc[-1]
highest_gas = gas_summary.iloc[0]
st.warning(
    f"- The lowest average efficiency is in **{lowest_eff['Process_Step']}** ({lowest_eff['Efficiency(%)']}%).\n"
    f"- The highest average gas consumption is in **{highest_gas['Process_Step']}** ({highest_gas['Gas_Consumption_m3']} m³ per step)."
)
st.markdown(
    "- **Action:** Review process parameters and operator practices for these steps. Consider process optimization or operator training to improve efficiency and reduce gas usage."
)

# --- Download filtered data ---
csv = filtered_df.to_csv(index=False)
st.download_button(
    label="📥 Download Filtered Data as CSV",
    data=csv,
    file_name="filtered_gas_heat_treatment.csv",
    mime="text/csv",
)
