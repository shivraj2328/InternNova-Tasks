# Task 6: Selecting, Filtering & Sorting Data
import pandas as pd
data = {
    'Name':['Ram','Sham','Madhav','Gopal'],
    'Roll_No':[101,102,103,104],
    'Age':[20,20,21,20],
    'Marks':[50,66,32,40],
    'City':['Pune','Mumbai','Pune','Kolkata']
}

df = pd.DataFrame(data)
print(df)
print("-------------------------------------")

print("Access specific column: ")
print(df['Name'])                   #Select specific columns

print("-------------------------------------")
print("Access specific row: ")
print(df.iloc[0])                   #Select specific rows

print("-------------------------------------")
print("Filtered data frame:")
print(df[df['Marks']>35])           #filtered records based on condition

print("-------------------------------------")
print("Multiple filtering conditions: ")
print(df[(df['Marks']>35)&(df['City']=="Pune")]) #multiple filtering conditions

print("-------------------------------------")
print("Ascending order: ")
print(df.sort_values(by='Marks'))  #ascending order

print("-------------------------------------")
print("Descending order: ")
print(df.sort_values(by='Marks',ascending=False)) #descending order