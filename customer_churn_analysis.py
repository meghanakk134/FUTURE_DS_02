import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('WA_Fn-UseC_-Telco-Customer-Churn-selected-columns.csv')
print(df.head())
print(df.info())
print(df.isnull().sum())
print(df['Churn'].value_counts())
if 'TotalCharges' in df.columns:
 df['TotalCharges']=pd.to_numeric(df['TotalCharges'],errors='coerce');print(df['TotalCharges'].sum())
