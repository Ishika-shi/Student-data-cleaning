import pandas as pd
import numpy as np
#loading the dataset
df = pd.read_csv('employee_data_raw.csv')
print(df.info())
print(df.head())
#handling missing values
df['Age'].fillna(df['Age'].median(), inplace=True)
df['Salary'].fillna(df['Salary'].mean(), inplace =True)   
print(df.info())
df['Name'] = df['Name'].fillna('Unknown')
print(df.info())
print(df.duplicated().sum())
#removing duplicates
df.drop_duplicates(inplace=True)
print(df.info())
#standardizing names
df['Name'] = df['Name'].str.title()
#handling outliers in Salary
q1 = df['Salary'].quantile(0.25)
q3 = df['Salary'].quantile(0.75)
iqr = q3 - q1
lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr
df = df[(df['Salary'] >= lower_bound) & (df['Salary'] <= upper_bound)]
print(df.info())
#changing data types
df['Age'] = df['Age'].astype(int)
print(df.info())
#final cleaned data
df.to_csv('employee_data_cleaned.csv', index=False)