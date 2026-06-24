import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("graphs", exist_ok=True)

# Load Data
df = pd.read_csv("sales_data.csv")

print("\nDATASET")
print(df)

# Basic Statistics
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# Correlation
print("\nCORRELATION")
print(df[['Price','Quantity','Rating']].corr())

# Category Sales
category_sales = df.groupby('Category')['Quantity'].sum()

plt.figure(figsize=(6,4))
category_sales.plot(kind='bar')
plt.title('Category Wise Sales')
plt.ylabel('Quantity Sold')
plt.tight_layout()
plt.savefig('graphs/category_sales.png')
plt.close()

# Price Distribution
plt.figure(figsize=(6,4))
plt.hist(df['Price'])
plt.title('Price Distribution')
plt.xlabel('Price')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig('graphs/price_distribution.png')
plt.close()

# Price vs Rating
plt.figure(figsize=(6,4))
plt.scatter(df['Price'], df['Rating'])
plt.title('Price vs Rating')
plt.xlabel('Price')
plt.ylabel('Rating')
plt.tight_layout()
plt.savefig('graphs/price_rating.png')
plt.close()

print("\nEDA COMPLETED SUCCESSFULLY")