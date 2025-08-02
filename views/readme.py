import streamlit as st

st.markdown(
    """
# 🏭 Dummy Gas Consumption Data for Aluminium Heat Treatment

This dataset simulates daily gas consumption in an aluminium heat treatment industry, covering all major process steps for each batch over two years (Monday–Friday, working days only).  
The data is designed for analysis of gas usage, process efficiency, and operator performance, and can be used to identify opportunities for process optimization without compromising product quality.

---

## 📦 **Data Structure**

| Column Name           | Data Type | Description                                                                 |
|-----------------------|-----------|-----------------------------------------------------------------------------|
| **Date**              | Date      | The date of the process (YYYY-MM-DD), only working days (Mon–Fri).          |
| **Batch**             | Integer   | Batch number for the day (1–3 per day, randomized).                         |
| **Process_Step**      | String    | The process step (e.g., Preheating, Solution Heat Treatment, etc.).         |
| **Furnace_Temperature** | Integer/None | Furnace temperature in °C (if applicable for the step).                |
| **Water_Temperature** | Integer/None | Water temperature in °C (if applicable for the step).                  |
| **Gas_Consumption_m3**| Float     | Gas consumption for the step (in m³).                                       |
| **Gas_Unit**          | String    | Unit of gas consumption (e.g., m³/furnace, m³/boiler).                      |
| **Process_Target**    | String    | The main objective of the process step (e.g., stabilize temperature, etc.). |
| **Operator**          | String    | Name of the operator responsible for the batch.                             |
| **Final_Result**      | String    | Final result of the process step: "OK" or "NG" (Not Good).                  |
| **Efficiency(%)**     | Float     | Efficiency of gas usage for the step (in %).                                |

---

## ⚙️ **Process Steps & Parameters**

| Step                       | Furnace Temp (°C) | Water Temp (°C) | Gas Consumption (m³) | Gas Unit     | Description / Target                                  |
|----------------------------|-------------------|-----------------|----------------------|---------------|-------------------------------------------------------|
| Preheating                 | 150–200           | -               | 2–3                  | m³/furnace    | Stabilize the temperature of the object before soaking |
| Solution Heat Treatment    | 510–540           | -               | 10–12                | m³/furnace    | Dissolve alloying elements into the aluminum matrix    |
| Quenching (Cooling)        | -                 | 15–30           | 1.5–2                | m³/boiler     | Freeze the structure of a solid solution              |
| Artificial Aging           | 160–190           | -               | 6–8                  | m³/furnace    | Precipitate strength particles (T5/T6 temper)         |
| Water Cooling Normalization| -                 | 30–40           | 2–3                  | m³/boiler     | Prevents thermal shock and surface cracking           |

---

## 🎯 **Use Cases**

- **Gas Consumption Analysis:** Track and compare gas usage across process steps, batches, and operators.
- **Efficiency Monitoring:** Identify which process steps or operators are most/least efficient.
- **Process Optimization:** Simulate the impact of method changes on gas usage and efficiency.
- **Operator Performance:** Analyze operator effect on process outcomes and resource usage.
- **Quality Control:** Correlate process parameters and gas usage with final results (OK/NG).

---

## 📝 **Notes**

- All data is randomly generated within realistic process parameter ranges.
- The dataset is suitable for dashboarding, analytics, and process improvement simulation.
- No actual product quality is compromised in this simulation.

---
"""
)
