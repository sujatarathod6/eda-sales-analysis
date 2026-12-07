import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(42)
n = 9994

df = pd.DataFrame({
    'Order Date': pd.to_datetime(np.random.choice(pd.date_range('2021-01-01', '2024-12-31'), n)),
    'Category': np.random.choice(['Technology', 'Furniture', 'Office Supplies'], n, p=[0.3, 0.25, 0.45]),
    'Region': np.random.choice(['West', 'East', 'Central', 'South'], n, p=[0.3, 0.3, 0.2, 0.2]),
    'Product Name': np.random.choice(['Laptop', 'Chair', 'Phone', 'Desk', 'Pen', 'Printer'], n),
    'Sales': np.random.randint(50, 5000, n),
    'Profit': np.random.randint(-500, 1500, n),
    'Discount': np.random.uniform(0, 0.4, n)
})

df['Year'] = df['Order Date'].dt.year
print(df.shape)
print(df.head())
print(df.info())
print(df.isnull().sum())
print(df.describe())

print("\nSales by Category:")
print(df.groupby('Category')['Sales'].sum().sort_values(ascending=False))

print("\nProfit by Region:")
print(df.groupby('Region')['Profit'].sum().sort_values(ascending=False))

print(df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10))

plt.figure(figsize=(8,5))
sns.barplot(x='Category', y='Sales', data=df, estimator=sum)
plt.title('Sales by Category')
plt.show()

plt.figure(figsize=(8,5))
sns.barplot(x='Region', y='Profit', data=df, estimator=sum)
plt.title('Profit by Region')
plt.show()

plt.figure(figsize=(10,5))
df.groupby('Year')['Sales'].sum().plot(kind='line', marker='o')
plt.title('Yearly Sales Trend')
plt.show()

print("Total Sales:", df['Sales'].sum())
print("Total Profit:", df['Profit'].sum())
print("Profit Margin:", round(df['Profit'].sum()/df['Sales'].sum()*100, 2), "%")
