"""
InsightForge - Statistics Module
Descriptive statistics: mean, median, std, variance, skewness, kurtosis, range
"""

import pandas as pd
import numpy as np


class StatisticsGenerator:

    def __init__(self, dataframe):
        self.df = dataframe.copy()

    def dataset_summary(self):
        return {
            "Rows": self.df.shape[0],
            "Columns": self.df.shape[1],
            "Missing Values": int(self.df.isnull().sum().sum()),
            "Duplicate Rows": int(self.df.duplicated().sum()),
            "Numeric Columns": int(len(self.df.select_dtypes(include=np.number).columns)),
            "Categorical Columns": int(len(self.df.select_dtypes(exclude=np.number).columns)),
            "Memory Usage (MB)": round(
                self.df.memory_usage(deep=True).sum() / 1024 / 1024, 2
            )
        }

    def numerical_statistics(self):
        numeric = self.df.select_dtypes(include=np.number)
        if numeric.empty:
            return {}
        stats = {}
        for column in numeric.columns:
            col_data = numeric[column].dropna()
            stats[column] = {
                "Count": int(col_data.count()),
                "Mean": round(float(col_data.mean()), 4),
                "Median": round(float(col_data.median()), 4),
                "Mode": (
                    round(float(col_data.mode().iloc[0]), 4)
                    if not col_data.mode().empty else "N/A"
                ),
                "Std Dev": round(float(col_data.std()), 4),
                "Variance": round(float(col_data.var()), 4),
                "Min": round(float(col_data.min()), 4),
                "Max": round(float(col_data.max()), 4),
                "Range": round(float(col_data.max() - col_data.min()), 4),
                "Skewness": round(float(col_data.skew()), 4),
                "Kurtosis": round(float(col_data.kurtosis()), 4),
                "Q1 (25%)": round(float(col_data.quantile(0.25)), 4),
                "Q3 (75%)": round(float(col_data.quantile(0.75)), 4),
                "IQR": round(float(col_data.quantile(0.75) - col_data.quantile(0.25)), 4),
            }
        return stats

    def categorical_statistics(self):
        categorical = self.df.select_dtypes(exclude=np.number)
        if categorical.empty:
            return {}
        result = {}
        for column in categorical.columns:
            result[column] = {
                "Unique Values": int(categorical[column].nunique()),
                "Most Frequent": (
                    str(categorical[column].mode().iloc[0])
                    if not categorical[column].mode().empty else "N/A"
                ),
                "Missing Values": int(categorical[column].isnull().sum()),
            }
        return result

    def missing_values(self):
        missing = self.df.isnull().sum()
        return missing[missing > 0].sort_values(ascending=False).to_dict()

    def correlation_matrix(self):
        numeric = self.df.select_dtypes(include=np.number)
        if numeric.empty:
            return pd.DataFrame()
        return numeric.corr()

    def numeric_columns(self):
        return list(self.df.select_dtypes(include=np.number).columns)

    def categorical_columns(self):
        return list(self.df.select_dtypes(exclude=np.number).columns)

    def generate_report(self):
        return {
            "Dataset Summary": self.dataset_summary(),
            "Numerical Statistics": self.numerical_statistics(),
            "Categorical Statistics": self.categorical_statistics(),
            "Missing Values": self.missing_values(),
            "Correlation Matrix": self.correlation_matrix(),
        }
