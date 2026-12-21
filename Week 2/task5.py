# Task 5: Reading and Inspecting Data

# Read the CSV file using Pandas
import pandas as pd
df = pd.read_csv(r'C:\Users\shivraj\Downloads\archive\iris.csv')  #read csv
print(df.head())                      #display 5 rows
print(df.tail())                      #display 5 tail
print(df.shape)                 #no of rows and columns
print(df.columns)               #display column names
print(df.dtypes)                      #datatypes
print(df.info())                      #info()
print(df.describe())                  #describe()