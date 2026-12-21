# Task 4: Pandas Series & Dataframe
import pandas as pd

# Create a Pandas Series
ser = pd.Series([10,20,30,40])
print(ser)

# Create a dataframe containing student or employee information
data = {
    'Name':['Ram','Sham','Gopal','Madhav'],
    'Roll_No':[101,102,103,104],
    'Age':[20,20,21,20]
}

df = pd.DataFrame(data)
print(df)            #display dataframe

print(df.columns)           #display column names
print(df.index)             #display index

df['Marks']=[89,90,88,91]   #add new column
print(df)                   #display updated dataframe

