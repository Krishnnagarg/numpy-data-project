#importing necessary library
import pandas as pd
import numpy as np

# load Dataset
df = pd.read_csv(r'C:\Users\hp\Desktop\Numpy\Indian Employee Dataset Project\employee_dataset.csv')
print(df.head())

# check Missing Values
print(df.isnull().sum())
print(df.dtypes) # check data types

# Check Unique Values 
# print(df["Salary_INR"].unique()) # check unique values in Salary_INR column to find out invalid values.

# replace invalid Values
df.replace(["Inf","inf","#NAME?"],np.nan,inplace=True) # purpose :- Convert bad values into proper missing values.

# Convert Columns to Numeric :- why? :-So mathematical operations work.

df["Salary_INR"] = pd.to_numeric(df["Salary_INR"],errors="coerce") # coerce :- it will convert invalid values to NaN. if we use errors="raise" then it will raise an error if it finds any invalid value.
df["Age"] = pd.to_numeric(df["Age"],errors="coerce")
df["Performance_Rating"] = pd.to_numeric(df["Performance_Rating"],errors='coerce')

# remove duplicates
df.drop_duplicates(inplace=True) # inplace=True means it will modify the original DataFrame. if we use inplace=False then it will return a new DataFrame without duplicates and original DataFrame will remain unchanged.

# Fill Missing Values

df["Age"] = df["Age"].fillna(df["Age"].median())
df["Salary_INR"] = df["Salary_INR"].fillna(df["Salary_INR"].mean())
df["Performance_Rating"] = df["Performance_Rating"].fillna(df["Performance_Rating"].median())
df["City"] = df["City"].fillna(df["City"].mode()[0])

print(df.isnull().sum()) # check if all missing values are handled or not.

df.to_csv("cleaned_employee_dataset.csv", index=False) # creeating new csv file with cleaned data.
