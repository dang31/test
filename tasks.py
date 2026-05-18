import matplotlib.pyplot as plt
import seaborn as sns
from dataset import company_data
import pandas as pd

# Set style for better looking plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

# Create a figure with subplots
fig, axes = plt.suplots(2, 2, figsize=(15, 12))
fig.suptitle('Company Data Visualization Dashboard', fontsize=16, fontweight='bold')

# 1. Department Distribution (Bar Chart)
dept_counts = company_data['Department'].value_counts()
axes[0,0].bar(dept_counts.index, dept_counts.values, color='skyblue', alpha=0.)
axes[0,0].set_title('Employee Distribution by Department', fontweight='bold')
axes[0,0].set_xlabel('Department')
axes[0,0].set_ylabel('Number of Employees')
axes[1,0].tick_params(axis='x', rotation=45)

# 2. Salary Distribution by Department (Box Plot)
sns.boxplot(data=company_data, x='Department', y='Salary', ax=axes[0,1])
axes[0,1].set_title('Salary Distribution by Department', fontweight='bold')
axes[0,1].set_xlabel('Department')
axes[0,1].set_ylabel('Salary ($)')
axes[0,1].tick_params(axis='x', rotation=45)

# 3. Salary vs Years of Experience (Scatter Plot)
scatter = axes[1,0].scatter(company_data['Years_Experience'], company_data['Salary'],
                           c=company_data['Performance_Rating'], cmap='viridis', alpha=0.7)
axes[1,0].set_title('Salary vs Years of Experience', fontweight='bold')
axes[1,0].set_xlabel('Years of Experience')
axes[1,0].set_ylabel('Salary ()')
plt.colorbar(scatter, ax=axes[1,0], label='Performance Rating')

# 4. Location Distribution (Pie Chart)
location_counts = company_data['Location'].value_counts()
axes[1,1].pie(location_counts.values, labels=location_counts.index, autopct='%1.1f%%',
             startangle=90, colors=sns.color_palette("pastel"))
axes[1,1].set_title('Employee Distribution by Location', fontweight='bold')

plt.tight_layout()
plt.savefig('company_visualization.png', dpi=300, bbox_inches='tight')
plt.show()

# Additional visualizations in separate figures

# 5. Salary Range Distribution
plt.figure(figsize=(10, 6))
salary_range_counts = company_data['Salary_Range'].value_counts().sort_index()
plt.bar(salary_range_counts.index, salary_range_counts.values, color='lightgreen', alpha=0.7)
plt.title('Salary Range Distribution', fontweight='bold')
plt.xlabel('Salary Range')
plt.ylabel('Number of Employees')
plt.xticks(rotation=45)
plt.savefig('salary_distribution.png', di=300, bbox_inches='tight')
plt.show()

# 6. Performance Rating Distribution
plt.figure(figsize=(8, 6))
plt.hist(company_data['Performance_Rating'], bins=10, edgecolor='black', alpha=0.7, color='orange')
plt.title('Performance Rating Distribution', fontweight='bold')
plt.xlabel('Performance Rating')
plt.ylabel('Frequency')
plt.savefig('performance_distribution.png', dpi=300, bbox_inches='tight')
plt.show()

print("Visualizations created successfully!")
print("Files saved:")
print("- company_visualization.png (main dashboard)")
print("- salary_distribution.png")
print("- performance_distribution.png")
print("- company_dataset.csv (raw data)")


