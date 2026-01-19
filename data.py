import pandas as pd
import matplotlib.pyplot as plt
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
#visualizing Age distribution
plt.hist(df['Age'], bins=10, color='blue', alpha=0.7)
plt.title('Age Distribution')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.show()

plt.scatter(df['Experience'], df['Salary'], alpha=0.7)
plt.xlabel("Experience")
plt.ylabel("Salary")
plt.title("Salary vs Experience")
plt.show()

# #experience Vs rating
plt.scatter(df['Experience'], df['PerformanceRating'], alpha=0.7, color='green')
plt.xlabel("Experience")
plt.ylabel("Performance Rating")
plt.title("Performance Rating vs Experience")
plt.show()

#visualizing Salary distribution
plt.hist(df['Salary'], bins=10, color='orange', alpha=0.7)
plt.title('Salary Distribution')
plt.xlabel('Salary')
plt.ylabel('Frequency')
plt.show()

#visualizing Experience distribution
plt.hist(df['Experience'], bins=10, color='purple', alpha=0.7)
plt.title('Experience Distribution')
plt.xlabel('Experience')
plt.ylabel('Frequency')
plt.show()
