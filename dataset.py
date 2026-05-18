import pandas as pd
import numpy as np

# Create a sample company dataset
np.random.seed(42)

departments = ['Engineering', 'Sales', 'Marketing', 'HR', 'Finance', 'Operations']
locations = ['New York', 'San Francisco', 'London', 'Tokyo', 'Sydney']

# Generate sample data
n_employees = 100
data = {
    'Employee_ID': range(1, n_employees + 1),
    'Name': [f'Employee_{i}' for i in range(1, n_employees + 1)],
    'Department': np.random.choice(departments, n_employees),
    'Location': np.random.choice(locations, n_employees),
    'Salary': np.random.normal(75000, 20000, n_employees).astype(int),
    'Years_Experience': np.random.randint(1, 20, n_employees),
    'Performance_Rating': np.random.uniform(1, 5, n_employees).round(1)
}

# Create DataFrame
df = pd.DataFrame(data)

# Ensure salaries are positive
df['Salary'] = df['Salary'].abs()

# Add some categorical data for better visualization
df['Salary_Range'] = pd.cut(df['Salary'],
                           bins=[0, 50000, 75000, 100000, 150000, float('inf')],
                           labels=['<50k', '50k-75k', '75k-100k', '100k-150k', '>150k'])

# Save to CSV for reference
df.to_csv('company_dataset.csv', index=False)

# Export the dataframe for use in other files
company_data = df
