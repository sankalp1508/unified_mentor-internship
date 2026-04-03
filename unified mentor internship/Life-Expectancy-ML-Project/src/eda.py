# src/eda.py

import matplotlib.pyplot as plt
import seaborn as sns


def correlation_heatmap(df):
    plt.figure(figsize=(12, 8))
    numeric_df = df.select_dtypes(include=['float64', 'int64'])
    sns.heatmap(numeric_df.corr(), cmap='coolwarm')
    plt.title("Correlation Heatmap")
    plt.show()


def scatter_plot(df, x_col, y_col):
    sns.scatterplot(x=x_col, y=y_col, data=df)
    plt.show()