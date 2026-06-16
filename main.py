import pandas as pd
import numpy as np

df = pd.read_csv("inventory.csv")

print("\n===== INVENTORY REPORT =====")
print(df)

# Calculate Stock Gap

df["Stock_Gap"] = (
    df["Current_Stock"]
    - df["Minimum_Stock"]
)

print("\n===== STOCK ANALYSIS =====")
print(df)

# Low Stock Products

low_stock = df[
    df["Current_Stock"]
    < df["Minimum_Stock"]
]

print("\n===== LOW STOCK ALERT =====")

if len(low_stock) == 0:
    print("All Products Have Sufficient Stock")

else:
    print(low_stock[
        ["Product",
         "Current_Stock",
         "Minimum_Stock"]
    ])

# Reorder Quantity

low_stock["Reorder_Quantity"] = (
    low_stock["Minimum_Stock"]
    - low_stock["Current_Stock"]
)

print("\n===== REORDER RECOMMENDATIONS =====")

if len(low_stock) > 0:
    print(
        low_stock[
            ["Product",
             "Reorder_Quantity"]
        ]
    )

# Inventory Statistics

average_stock = np.mean(df["Current_Stock"])

print("\nAverage Inventory Level:")
print(round(average_stock, 2))

highest_stock = df.loc[
    df["Current_Stock"].idxmax()
]

print("\nHighest Stock Product:")
print(highest_stock["Product"])

print("Stock Level:")
print(highest_stock["Current_Stock"])