# 🏭 Aluminium Heat Treatment Gas Consumption & Process Analytics

This repository contains a Streamlit application and a dummy dataset simulating gas consumption and process parameters in an aluminium heat treatment industry. The project aims to provide insights into gas usage efficiency, process performance, and operator impact, facilitating data-driven optimization.

---

## 🎯 Project Objectives

The main goals of this project are:

- **Visualize Gas Consumption:** Track and analyze gas usage across different process steps, batches, and over time.
- **Monitor Process Efficiency:** Identify the efficiency of gas usage for each process step and overall.
- **Evaluate Operator Performance:** Understand how different operators influence gas consumption and final process results.
- **Identify Optimization Opportunities:** Pinpoint areas where process parameters or operator practices can be improved to reduce gas consumption and enhance efficiency without compromising product quality.
- **Quality Control Insights:** Correlate process parameters and gas usage with the final outcome (OK/NG) to improve quality.

---

## 📦 Data Structure

The `dummy_gas_heat_treatment.csv` dataset contains simulated data for two years (2022-2023), covering daily operations (Monday-Friday). Each row represents a specific process step for a given batch.

| Column Name           | Data Type    | Description                                                                 |
| --------------------- | ------------ | --------------------------------------------------------------------------- |
| `Date`                | Date         | The date of the process (YYYY-MM-DD), only working days (Mon–Fri).          |
| `Batch`               | Integer      | Batch number for the day (1–3 per day, randomized).                         |
| `Process_Step`        | String       | The process step (e.g., Preheating, Solution Heat Treatment, etc.).         |
| `Furnace_Temperature` | Integer/None | Furnace temperature in °C (if applicable for the step).                     |
| `Water_Temperature`   | Integer/None | Water temperature in °C (if applicable for the step).                       |
| `Gas_Consumption_m3`  | Float        | Gas consumption for the step (in m³).                                       |
| `Gas_Unit`            | String       | Unit of gas consumption (e.g., m³/furnace, m³/boiler).                      |
| `Process_Target`      | String       | The main objective of the process step (e.g., stabilize temperature, etc.). |
| `Operator`            | String       | Name of the operator responsible for the batch.                             |
| `Final_Result`        | String       | Final result of the process step: "OK" or "NG" (Not Good).                  |
| `Efficiency(%)`       | Float        | Efficiency of gas usage for the step (in %).                                |

---

## ⚙️ Process Steps & Parameters

The dataset simulates the following key heat treatment process steps with their typical parameters:

| Step                        | Furnace Temp (°C) | Water Temp (°C) | Gas Consumption (m³) | Gas Unit   | Description / Target                                   |
| --------------------------- | ----------------- | --------------- | -------------------- | ---------- | ------------------------------------------------------ |
| Preheating                  | 150–200           | -               | 2–3                  | m³/furnace | Stabilize the temperature of the object before soaking |
| Solution Heat Treatment     | 510–540           | -               | 10–12                | m³/furnace | Dissolve alloying elements into the aluminum matrix    |
| Quenching (Cooling)         | -                 | 15–30           | 1.5–2                | m³/boiler  | Freeze the structure of a solid solution               |
| Artificial Aging            | 160–190           | -               | 6–8                  | m³/furnace | Precipitate strength particles (T5/T6 temper)          |
| Water Cooling Normalization | -                 | 30–40           | 2–3                  | m³/boiler  | Prevents thermal shock and surface cracking            |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- `pip` (Python package installer)

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/ReskyIndrawan/koyosangyo-data-engineering
    ```
2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    ```
3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    _(You'll need to create a `requirements.txt` file. See "Generating `requirements.txt`" below.)_

### Generating Dummy Data

The `generate_dummy_data.py` script is used to create the `dummy_gas_heat_treatment.csv` file.

```bash
python generate_dummy_data.py
```
