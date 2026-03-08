
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def revenue_trend(df):
    revenue = df.groupby('order_year')['final_amount_inr'].sum()
    revenue.plot(kind='line', marker='o')
    plt.title("Revenue Trend 2015-2025")
    plt.xlabel("Year")
    plt.ylabel("Revenue")
    plt.show()

def category_performance(df):
    cat = df.groupby('category')['final_amount_inr'].sum().sort_values()
    cat.plot(kind='barh')
    plt.title("Category Performance")
    plt.show()

def payment_evolution(df):
    pivot = pd.crosstab(df['order_year'], df['payment_method'])
    pivot.plot(kind='area', stacked=True)
    plt.title("Payment Method Evolution")
    plt.show()
