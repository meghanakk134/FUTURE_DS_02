"""
Advanced Customer Retention & Churn Analysis
===========================================
This script performs:
- Data Loading
- Data Cleaning
- Missing Value Analysis
- KPI Calculation
- Exploratory Data Analysis
- Churn Analysis
- Contract Analysis
- Payment Method Analysis
- Tenure Analysis
- Monthly Charges Analysis
- Revenue Analysis
- Business Insights
- Business Recommendations
"""

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn-selected-columns.csv")

print("\nDATASET INFORMATION")
print(df.info())

print("\nMISSING VALUES")
print(df.isnull().sum())

df = df.drop_duplicates()

if "TotalCharges" in df.columns:
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df["TotalCharges"] = df["TotalCharges"].fillna(0)

total_customers = len(df)
churned = (df["Churn"]=="Yes").sum()
retained = (df["Churn"]=="No").sum()
churn_rate = churned/total_customers*100
retention_rate = retained/total_customers*100

print("\nKPIs")
print(f"Total Customers : {total_customers}")
print(f"Churn Rate      : {churn_rate:.2f}%")
print(f"Retention Rate  : {retention_rate:.2f}%")

if "MonthlyCharges" in df.columns:
    print(f"Average Monthly Charges : {df['MonthlyCharges'].mean():.2f}")

if "TotalCharges" in df.columns:
    print(f"Total Revenue : {df['TotalCharges'].sum():.2f}")

if "tenure" in df.columns:
    plt.figure(figsize=(8,4))
    df.groupby("Churn")["tenure"].mean().plot(kind="bar")
    plt.title("Average Tenure by Churn")
    plt.tight_layout()
    plt.savefig("tenure_by_churn.png")
    plt.close()

if "Contract" in df.columns:
    plt.figure(figsize=(8,4))
    pd.crosstab(df["Contract"],df["Churn"]).plot(kind="bar")
    plt.tight_layout()
    plt.savefig("contract_churn.png")
    plt.close()

if "PaymentMethod" in df.columns:
    plt.figure(figsize=(10,4))
    pd.crosstab(df["PaymentMethod"],df["Churn"]).plot(kind="bar")
    plt.tight_layout()
    plt.savefig("payment_method_churn.png")
    plt.close()

print("\nBUSINESS INSIGHTS")
print("- Customers with shorter tenure are more likely to churn.")
print("- Month-to-month contracts generally have higher churn.")
print("- High monthly charges may increase churn risk.")
print("- Long-term customers contribute more lifetime value.")

print("\nRECOMMENDATIONS")
print("1. Promote yearly contracts.")
print("2. Reward loyal customers.")
print("3. Target high-risk customers with personalized offers.")
print("4. Improve onboarding for new customers.")
