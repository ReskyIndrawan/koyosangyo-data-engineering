import streamlit as st
import pandas as pd

st.header("📦 Data Structure: Dummy Gas Consumption for Aluminium Heat Treatment")

# Load data
df = pd.read_csv("./data/dummy_gas_heat_treatment.csv")

# Tabel deskripsi kolom
column_info = [
    {
        "Column Name": "Date",
        "Data Type": "Date",
        "Description": "The date of the process (YYYY-MM-DD), only working days (Mon–Fri).",
    },
    {
        "Column Name": "Batch",
        "Data Type": "Integer",
        "Description": "Batch number for the day (1–3 per day, randomized).",
    },
    {
        "Column Name": "Process_Step",
        "Data Type": "String",
        "Description": "The process step (e.g., Preheating, Solution Heat Treatment, etc.).",
    },
    {
        "Column Name": "Furnace_Temperature",
        "Data Type": "Integer/None",
        "Description": "Furnace temperature in °C (if applicable for the step).",
    },
    {
        "Column Name": "Water_Temperature",
        "Data Type": "Integer/None",
        "Description": "Water temperature in °C (if applicable for the step).",
    },
    {
        "Column Name": "Gas_Consumption_m3",
        "Data Type": "Float",
        "Description": "Gas consumption for the step (in m³).",
    },
    {
        "Column Name": "Gas_Unit",
        "Data Type": "String",
        "Description": "Unit of gas consumption (e.g., m³/furnace, m³/boiler).",
    },
    {
        "Column Name": "Process_Target",
        "Data Type": "String",
        "Description": "The main objective of the process step.",
    },
    {
        "Column Name": "Operator",
        "Data Type": "String",
        "Description": "Name of the operator responsible for the batch.",
    },
    {
        "Column Name": "Final_Result",
        "Data Type": "String",
        "Description": "Final result of the process step: 'OK' or 'NG'.",
    },
    {
        "Column Name": "Efficiency(%)",
        "Data Type": "Float",
        "Description": "Efficiency of gas usage for the step (in %).",
    },
]
desc_df = pd.DataFrame(column_info)

st.markdown("### 📝 Column Descriptions")
st.dataframe(desc_df, use_container_width=True)

st.markdown("### 👀 Data Preview")
st.dataframe(df.head(10), use_container_width=True)

# Optional: Show basic info
st.markdown(f"**Total records:** {len(df):,}")
st.markdown(f"**Date range:** {df['Date'].min()} to {df['Date'].max()}")
