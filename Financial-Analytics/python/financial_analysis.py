import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/finance_data.csv")

# Convert date column
df['date'] = pd.to_datetime(df['date'])
df['month'] = df['date'].dt.month

# Calculate totals
total_income = df[df['type'] == 'Income']['amount'].sum()
total_expense = df[df['type'] == 'Expense']['amount'].sum()

print("Total Income:", total_income)
print("Total Expense:", total_expense)
print("Profit/Loss:", total_income - total_expense)

# Category-wise expense
category_expense = df[df['type'] == 'Expense'].groupby('category')['amount'].sum()

category_expense.plot(kind='bar')
plt.title("Category-wise Expense")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.show()

# Monthly profit/loss
monthly_profit = df.groupby('month').apply(
    lambda x: x[x['type'] == 'Income']['amount'].sum() -
              x[x['type'] == 'Expense']['amount'].sum()
)

monthly_profit.plot(marker='o')
plt.title("Monthly Profit/Loss Trend")
plt.xlabel("Month")
plt.ylabel("Profit")
plt.show()
