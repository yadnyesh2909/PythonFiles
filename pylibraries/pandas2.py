import pandas as pd

# Creating a dataframe
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 40],
    'Salary': [50000, 60000, 70000, 80000]
}

df = pd.DataFrame(data)

# Basic operations
print("Dataframe:\n", df)
print("\n Summary statistics:\n", df.describe())    # get summary statistics
print("\n Average Age:", df['Age'].mean())          # mean of age column

# Filtering data (Employees with salary > 60000)
high_salary = df[df['Salary'] > 60000]
print("\nEmployees with salary > 60000:\n", high_salary)

#sorting by salary
sorted_df = df.sort_values(by= 'Salary', ascending=False)
print("\nSorted DataFrame by Salary:\n", sorted_df)