import pandas as pd
import matplotlib.pyplot as plt

# Monthly Expense Data
data = {
    "Category": ["Food", "Travel", "Shopping", "Bills", "Entertainment"],
    "Amount": [2500, 1200, 3000, 1800, 1500]
}

# Create DataFrame
df = pd.DataFrame(data)

# Total Expense
total = df["Amount"].sum()
print("Total Monthly Expense =", total)

# Pie Chart
plt.pie(df["Amount"], labels=df["Category"], autopct="%1.1f%%")
plt.title("Student Monthly Expenses")
plt.show()
