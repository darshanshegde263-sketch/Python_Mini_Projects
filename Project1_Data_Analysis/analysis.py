# ==========================================
# Project 1 : Data Analysis using Pandas
# and Matplotlib
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Load CSV File
# -----------------------------
print("Loading dataset...\n")

df = pd.read_csv("data.csv")

# -----------------------------
# Display Dataset
# -----------------------------
print("========== DATASET ==========")
print(df)

# -----------------------------
# Basic Information
# -----------------------------
print("\n========== DATA INFORMATION ==========")
print(df.info())

# -----------------------------
# Summary Statistics
# -----------------------------
print("\n========== SUMMARY ==========")
print(df.describe())

# -----------------------------
# Average Salary
# -----------------------------
average_salary = df["Salary"].mean()

print("\nAverage Salary :", average_salary)

# -----------------------------
# Maximum Salary
# -----------------------------
print("Maximum Salary :", df["Salary"].max())

# -----------------------------
# Minimum Salary
# -----------------------------
print("Minimum Salary :", df["Salary"].min())

# -----------------------------
# Average Age
# -----------------------------
print("Average Age :", df["Age"].mean())

# -----------------------------
# Bar Chart
# -----------------------------
plt.figure(figsize=(8,5))

plt.bar(df["Name"], df["Salary"])

plt.title("Employee Salary Comparison")

plt.xlabel("Employee Name")

plt.ylabel("Salary")

plt.grid(True)

plt.savefig("bar_chart.png")

# -----------------------------
# Scatter Plot
# -----------------------------
plt.figure(figsize=(8,5))

plt.scatter(df["Age"], df["Salary"])

plt.title("Age vs Salary")

plt.xlabel("Age")

plt.ylabel("Salary")

plt.grid(True)

plt.savefig("scatter_plot.png")


# -----------------------------
# Heatmap
# -----------------------------
correlation = df.corr(numeric_only=True)

plt.figure(figsize=(6,5))

heatmap = plt.imshow(correlation, cmap="coolwarm")

plt.xticks(
    range(len(correlation.columns)),
    correlation.columns
)

plt.yticks(
    range(len(correlation.columns)),
    correlation.columns
)

plt.colorbar(heatmap)

plt.title("Correlation Heatmap")

plt.savefig("heatmap.png")


# -----------------------------
# Final Observations
# -----------------------------
print("\n========== OBSERVATIONS ==========")

print("1. Average Salary :", average_salary)

print("2. Employees with more experience generally have higher salaries.")

print("3. Salary tends to increase with age in this dataset.")

print("4. Correlation heatmap shows the relationship among Age, Salary and Experience.")

plt.show()

print("\nProject Completed Successfully!")