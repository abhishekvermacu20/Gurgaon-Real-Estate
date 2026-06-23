# Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

# Load the dataset
df = pd.read_csv('dataset.csv')
# print(df.head())

# Basic Dataset Overview
print(df.shape)
print(df.info())
print(df.describe())

# Cleaning the dataset
# Standardize column names
print(df.columns)
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
print(df.columns)

# Convert Numeric columns
print(df.dtypes)
df['price'] = df['price'].astype(str).str.replace(',', '').astype(int)
df['area'] = df['area'].astype(str).str.replace(',', '').astype(int)
print(df.dtypes)
df['rate_per_sqft'] = df['rate_per_sqft'].astype(str).str.replace(',', '').astype(int)
print(df.dtypes)

# Clean categorical columns
# print(df.columns)
# print(df.info())
print(df['status'].value_counts())

df['status'] = df['status'].str.strip().str.lower()
print(df['status'].value_counts())
print(df['rera_approval'].value_counts())
df['rera_approval'] = df['rera_approval'].str.strip().str.lower()
print(df['rera_approval'].value_counts())
print(df['flat_type'].value_counts())
df['flat_type'] = df['flat_type'].str.strip().str.lower()

# Drop Duplicates
print(df.shape)
df.drop_duplicates(inplace=True)
print(df.shape)

# What is the costliest flat?
print(df['price'].max())
print(df['price'].idxmax())
print(f"The costliest flat is {df.loc[df['price'].idxmax()]}")

# Which locality has the highest average price?
print(df['locality'].value_counts())
print(df['locality'].count())
locality_price = df.groupby('locality')['price'].mean().sort_values(ascending=False) 
print(f"The locality with the highest average price is {locality_price.idxmax()}")

# Which locality has the highest average price per sqft?
locality_per_sqft = df.groupby('locality')['rate_per_sqft'].mean().sort_values(ascending=False)
print(f"The locality with the highest average price per sqft is {locality_per_sqft.idxmax()}")

# Ready-to-move vs Under-construction pricing
print(df['status'].value_counts())
vs1 = df.groupby('status')['price'].mean().sort_values(ascending=False)
vs2 = df.groupby('status')['price'].mean().sort_values(ascending=False)
print(vs1)
print(vs2)

# Does RERA approval affect pricing?
# print(df['rera_approval'].value_counts())
print("Rera approval pricing:")
print(df.groupby("rera_approval")["price"].median())


# How does area impact price?
print(df['area'].sort_values(ascending=False))
sns.scatterplot(x='area', y='price', data=df)
plt.title('Area vs Price')
plt.xlabel('Area (sqft)')
plt.ylabel('Price (INR)')
# plt.show()

# Which BHK configuration is most expensive?
print("BHK configuration pricing:")
print(df['bhk_count'].sort_values(ascending=False))
print(df.groupby('bhk_count')['price'].median().idxmax())

# Which property type is the costliest?
print(df['flat_type'].value_counts())
print(df.groupby('flat_type')['price'].mean().sort_values(ascending=False))

