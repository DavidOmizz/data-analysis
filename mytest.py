# import pandas as pd
# import matplotlib
# matplotlib.use("Agg")  # Use a non-GUI backend (helpful if you’re running on a server with no display)
# import matplotlib.pyplot as plt


# # 1. Load the dataset
# df = pd.read_csv("dummy-data.csv")  # replace with your file path

# # 2. Convert Transaction Date to datetime
# df["Transaction Date"] = pd.to_datetime(df["Transaction Date"])

# # 3. Sort by Customer ID and Transaction Date
# df = df.sort_values(by=["Customer ID", "Transaction Date"])

# # 4. Count how many previous purchases each customer has made
# df["Previous Purchases"] = df.groupby("Customer ID").cumcount()

# # 5. Assign engagement tier
# def assign_tier(x):
#     if x == 0:
#         return "New"
#     elif 1 <= x <= 4:
#         return "Active"
#     else:
#         return "Power User"

# df["Engagement Tier"] = df["Previous Purchases"].apply(assign_tier)

# # 6. Calculate total revenue by engagement tier
# revenue_by_tier = df.groupby("Engagement Tier")["Transaction Amount"].sum().round(2)
# print("Revenue by Tier:\n", revenue_by_tier)

# # 7. Create "Month-Year" column for time series
# df["Month-Year"] = df["Transaction Date"].dt.to_period("M").astype(str)

# # --------------------------
# # Chart 1: Multi-line chart (Monthly revenue by Region)
# # --------------------------
# monthly_revenue = df.groupby(["Month-Year", "Region"])["Transaction Amount"].sum().reset_index()
# monthly_pivot = monthly_revenue.pivot(index="Month-Year", columns="Region", values="Transaction Amount")

# plt.figure(figsize=(14,7))
# monthly_pivot.plot(kind="line", marker="o", ax=plt.gca())
# plt.title("Monthly Revenue Trends by Region (Jan 2022 - Dec 2024)")
# plt.xlabel("Month-Year")
# plt.ylabel("Revenue")
# plt.xticks(rotation=45)
# plt.legend(title="Region")
# plt.tight_layout()
# plt.show()

# # --------------------------
# # Chart 2: Bar chart (Revenue by Category in 2024)
# # --------------------------
# df_2024 = df[df["Transaction Date"].dt.year == 2024]
# category_revenue_2024 = df_2024.groupby("Category")["Transaction Amount"].sum().reset_index()

# plt.figure(figsize=(10,6))
# plt.bar(category_revenue_2024["Category"], category_revenue_2024["Transaction Amount"])
# plt.title("Revenue by Category (2024)")
# plt.xlabel("Category")
# plt.ylabel("Revenue")
# plt.xticks(rotation=45)
# plt.tight_layout()
# # plt.show()

# # Save chart as PNG
# plt.savefig("revenue_by_category_2024.png")

# print("✅ Chart saved as revenue_by_category_2024.png")



import pandas as pd
import matplotlib
matplotlib.use("Agg")  # Use a non-GUI backend (helpful if you’re running on a server with no display)
import matplotlib.pyplot as plt


# 1. Load the dataset
df = pd.read_csv("dummy-data.csv")  # replace with your file path

# 2. Convert Transaction Date to datetime
df["Transaction Date"] = pd.to_datetime(df["Transaction Date"])

# 3. Sort by Customer ID and Transaction Date
df = df.sort_values(by=["Customer ID", "Transaction Date"])

# 4. Count how many previous purchases each customer has made
df["Previous Purchases"] = df.groupby("Customer ID").cumcount()
# customer_summary = df.groupby("Customer ID")["Previous Purchases"].max() + 1
# print(customer_summary)


# 5. Assign engagement tier
def assign_tier(x):
    if x == 0:
        return "New"
    elif 1 <= x <= 4:
        return "Active"
    else:
        return "Power User"

df["Engagement Tier"] = df["Previous Purchases"].apply(assign_tier)
# df["Engagement Tier"] = df["Previous Purchases"].apply(assign_tier)
# print(df)

# 6. Calculate total revenue by engagement tier
revenue_by_tier = df.groupby("Engagement Tier")["Transaction Amount"].sum().round(2)
print("Revenue by Tier:\n", revenue_by_tier)

# Plot revenue by engagement tier
plt.figure(figsize=(8,6))
revenue_by_tier.plot(kind="bar", color=["#4CAF50", "#2196F3", "#FF9800"])  # optional custom colors
plt.title("Revenue by Engagement Tier")
plt.xlabel("Engagement Tier")
plt.ylabel("Revenue")
plt.xticks(rotation=0)  # keep labels horizontal
plt.tight_layout()
# plt.show()

# Save chart as PNG
plt.savefig("customer_engagement.png")
print("✅ Chart saved as customer_engagement.png")

# 7. Create "Month-Year" column for time series
df["Month-Year"] = df["Transaction Date"].dt.to_period("M").astype(str)

# --------------------------
# Chart 1: Multi-line chart (Monthly revenue by Region)
# --------------------------
monthly_revenue = df.groupby(["Month-Year", "Region"])["Transaction Amount"].sum().reset_index()
monthly_pivot = monthly_revenue.pivot(index="Month-Year", columns="Region", values="Transaction Amount")

plt.figure(figsize=(14,7))
monthly_pivot.plot(kind="line", marker="o", ax=plt.gca())
plt.title("Monthly Revenue Trends by Region (Jan 2022 - Dec 2024)")
plt.xlabel("Month-Year")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.legend(title="Region")
plt.tight_layout()
# plt.show()

# Save chart as PNG
# plt.savefig("monthly_revenue_2024.png")
# print("✅ Chart saved as monthly_revenue_2024.png")

# --------------------------
# Chart 2: Bar chart (Revenue by Category in 2024)
# --------------------------
df_2024 = df[df["Transaction Date"].dt.year == 2024]
category_revenue_2024 = df_2024.groupby("Category")["Transaction Amount"].sum().reset_index()

plt.figure(figsize=(10,6))
plt.bar(category_revenue_2024["Category"], category_revenue_2024["Transaction Amount"])
plt.title("Revenue by Category (2024)")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
# plt.show()

# Save chart as PNG
# plt.savefig("revenue_by_category_2024.png")
# print("✅ Chart saved as revenue_by_category_2024.png")
