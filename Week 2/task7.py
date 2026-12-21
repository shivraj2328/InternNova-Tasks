# Task 7: Handling missing values

import numpy as np
import pandas as pd
data = {
    'Name': ['Ram', 'Sham', 'Madhav', 'Gopal'],
    'Roll_No': [101, np.nan, 103, 104],
    'Age': [20, 20, 21, 20],
    'Marks': [50, np.nan, 32, 40],
    'City': ['Pune', 'Mumbai', 'Pune', 'Kolkata']
}

df = pd.DataFrame(data)
print(df)
print("-------------------------------------")

print("Missing values using isnull and isna: ")
print(df.isnull())
print(df.isna())
print("-------------------------------------")

print("missing values in each columns: ")
print(df.isnull().sum())
print("-------------------------------------")

print("Removing rows containing missing values: ")
print(df.dropna())
print("-------------------------------------")

print("fill missing values:")
updated = df.fillna(0)

print(df)
print(updated)