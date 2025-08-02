import pandas as pd
import numpy as np
import random

np.random.seed(42)
random.seed(42)

# 1. Generate working day (monday-friday) in 2 years
dates = pd.bdate_range(start="2022-01-01", end="2023-12-31", freq="B")

# 2. List Operator (example 8 peoples)
operators = ["Budi", "Siti", "Andi", "Rina", "Joko", "Dewi", "Agus", "Lina"]

# 3. Process definition & parameter
process_list = [
    {
        "Step": "Preheating",
        "Furnace_Temperature": (150, 200),
        "Water_Temperature": (None, None),
        "Gas_Consumption": (2, 3),
        "Unit": "m3/furnace",
        "Target": "Stabilize the temperature of the object before soaking",
    },
    {
        "Step": "Solution Heat Treatment",
        "Furnace_Temperature": (510, 540),
        "Water_Temperature": (None, None),
        "Gas_Consumption": (10, 12),
        "Unit": "m3/furnace",
        "Target": "Dissolving alloying elements into the aluminum matrix",
    },
    {
        "Step": "Quenching (Cooling)",
        "Furnace_Temperature": (None, None),
        "Water_Temperature": (15, 30),
        "Gas_Consumption": (1.5, 2),
        "Unit": "m3/boiler",
        "Target": "Freezing the structure of a solid solution",
    },
    {
        "Step": "Artificial Aging",
        "Furnace_Temperature": (160, 190),
        "Water_Temperature": (None, None),
        "Gas_Consumption": (6, 8),
        "Unit": "m3/furnace",
        "Target": "Precipitate strength particles (T5/T6 temper)",
    },
    {
        "Step": "Water Cooling Normalization",
        "Furnace_Temperature": (None, None),
        "Water_Temperature": (30, 40),
        "Gas_Consumption": (2, 3),
        "Unit": "m3/boiler",
        "Target": "Prevents thermal shock and surface cracking",
    },
]

# 4. Daily data simulation
rows = []
for date in dates:
    n_batch = random.randint(1, 3)  # 1-3 daily batch
    for batch in range(1, n_batch + 1):
        operator = random.choice(operators)
        aging_method = random.choice(["T5", "T6"])
        for process in process_list:
            furnace_temp = (
                np.random.randint(*process["Furnace_Temperature"])
                if process["Furnace_Temperature"][0]
                else None
            )
            water_temp = (
                np.random.randint(*process["Water_Temperature"])
                if process["Water_Temperature"][0]
                else None
            )
            gas_consumption = round(np.random.uniform(*process["Gas_Consumption"]), 2)
            target = process["Target"]

            # Modify target/aging method
            if process["Step"] == "Artificial Aging":
                target = f"Precipitate strength particles (temper {aging_method})"
            if process["Step"] == "Quenching (Cooling)":
                quench_method = random.choice(["regular air", "boiler"])
                target = f"Freezing the structure of a solid solution ({quench_method})"

            # Final result: 95% OK, 5% NG
            final_result = np.random.choice(["OK", "NG"], p=[0.95, 0.05])

            # Efficiency: 90-100% if OK, 75-90% if NG
            if final_result == "OK":
                efficiency = round(np.random.uniform(90, 100), 1)
            else:
                efficiency = round(np.random.uniform(75, 90), 1)

            rows.append(
                {
                    "Date": date.strftime("%Y-%m-%d"),
                    "Batch": batch,
                    "Process_Step": process["Step"],
                    "Furnace_Temperature": furnace_temp,
                    "Water_Temperature": water_temp,
                    "Gas_Consumption_m3": gas_consumption,
                    "Gas_Unit": process["Unit"],
                    "Process_Target": target,
                    "Operator": operator,
                    "Final_Result": final_result,
                    "Efficiency(%)": efficiency,
                }
            )

# 5. Create DataFrame
df = pd.DataFrame(rows)

# 6. Save to CSV
df.to_csv("data/dummy_gas_heat_treatment.csv", index=False)
