import pandas as pd
# import matplotlib.pyplot as plt
import matplotlib
matplotlib.use("Agg")  # Use a non-GUI backend
import matplotlib.pyplot as plt

# You’re given a CSV file containing Customer Name, Order Date, Order Amount, and Country. Your task is to:
# 1. Make a copy of the file.
# 2. Calculate the total order value for "John Doe", but only include orders greater than $100.
# 3. Identify the country with the highest total revenue, but only include orders where the amount is greater than $100 in your calculation.
# 4. Calculate the average order amount across all orders over $100
# 5. Create a bar chart showing total revenue by country, using only orders over $50.


# === Step 1: Load CSV ===
df = pd.read_csv("test-data.csv")
# === Step 2: Make a copy ===
df_copy = df.copy()

john_doe_total = df_copy[
    (df_copy["Customer Name"] == "John Doe") & 
    (df_copy["Order Amount"] > 100)
]["Order Amount"].sum()

# print(f"Total order value for John Doe (> $100): {john_doe_total}")


# === Step 4: Country with highest revenue (orders > $100) ===
country_revenue = df_copy[
    df_copy["Order Amount"] > 100
].groupby("Country")["Order Amount"].sum()

highest_country = country_revenue.idxmax() 
highest_country_revenue = country_revenue.max()

# print(f"Highest revenue country (> $100): {highest_country} with {highest_country_revenue}")


# === Step 5: Average order amount (orders > $100) ===
avg_order_amount = df_copy[df_copy["Order Amount"] > 100]["Order Amount"].mean()
# print(f"Average order amount over $100: {avg_order_amount}")
# print(f"Average order amount over $100: {round(avg_order_amount)}")


# === Step 6: Bar chart (orders > $50) ===
country_revenue_chart = df_copy[df_copy["Order Amount"] > 50].groupby("Country")["Order Amount"].sum()

plt.figure(figsize=(8, 5))
country_revenue_chart.plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Total Revenue by Country (Orders > $50)")
plt.xlabel("Country")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

# Save chart as PNG
plt.savefig("revenue_by_country.png")

print("✅ Chart saved as revenue_by_country.png")

# Print 193.1451612903226 rounded to the nearest whole number
# print(round(193.1451612903226))
