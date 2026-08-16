import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
print("Libraries imported successfully!")
sns.set_theme(style="whitegrid")
df = pd.read_csv("../data/SampleSuperstore.csv",encoding='latin-1')
df.head()
df.shape
df.columns
df.info()
df.describe()
df.describe(include="object")
df.isnull.sum()
(df.isnull().sum()/len(df))*100
df=df.dropna()
df["City"]=df["City"].fillna("Unknown")
df["Sales"] = df["Sales"].fillna(df["Sales"].median())
df.duplicated().sum()
df=df.drop_duplicates()
df.duplicated().sum()
df["Order Date"].dtype
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
df["Month_Name"] = df["Order Date"].dt.month_name()
df[["Sales", "Quantity", "Discount", "Profit"]].describe()
df[df["Sales"] < 0]
df[df["Quantity"]<0]
Q1 = df["Sales"].quantile(0.25)
Q3 = df["Sales"].quantile(0.75)
IQR=Q3-Q1
lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR
df = df[
    (df["Sales"] >= lower_limit) &
    (df["Sales"] <= upper_limit)
]
df.to_csv("../data/SampleSuperstore_cleaned.csv", index=False)