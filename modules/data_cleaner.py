"""
InsightForge - Enhanced Data Cleaning Module
Handles: missing values, duplicates, whitespace, dates, outlier detection, standardization
"""

import pandas as pd
import numpy as np
import os
import re


class DataCleaner:

    def __init__(self, dataframe):
        self.df = dataframe.copy()
        self.report = {}

    def dataset_info(self):
        self.report["Rows Before Cleaning"] = self.df.shape[0]
        self.report["Columns"] = self.df.shape[1]

    def remove_duplicates(self):
        before = self.df.shape[0]
        self.df.drop_duplicates(inplace=True)
        after = self.df.shape[0]
        self.report["Duplicates Removed"] = before - after

    def handle_missing_values(self):
        missing_before = self.df.isnull().sum().sum()

        numeric_columns = self.df.select_dtypes(include=np.number).columns
        categorical_columns = self.df.select_dtypes(exclude=np.number).columns

        for col in numeric_columns:
            self.df[col] = self.df[col].fillna(self.df[col].median())

        for col in categorical_columns:
            mode = self.df[col].mode()
            if len(mode) > 0:
                self.df[col] = self.df[col].fillna(mode[0])
            else:
                self.df[col] = self.df[col].fillna("Unknown")

        missing_after = self.df.isnull().sum().sum()
        self.report["Missing Values Filled"] = int(missing_before - missing_after)

    def remove_empty_columns(self):
        before = self.df.shape[1]
        self.df.dropna(axis=1, how="all", inplace=True)
        after = self.df.shape[1]
        self.report["Empty Columns Removed"] = before - after

    def trim_spaces(self):
        object_columns = self.df.select_dtypes(include="object").columns
        for col in object_columns:
            self.df[col] = self.df[col].astype(str).str.strip()
        self.report["Whitespace Trimmed"] = "Yes"

    def standardize_column_names(self):
        """Standardize column names: lowercase, replace spaces with underscores"""
        original = list(self.df.columns)
        self.df.columns = [
            re.sub(r'\s+', '_', col.strip().lower())
            for col in self.df.columns
        ]
        changed = sum(1 for o, n in zip(original, self.df.columns) if o != n)
        self.report["Column Names Standardized"] = changed

    def convert_dates(self):
        converted = 0
        for col in self.df.columns:
            if self.df[col].dtype == object:
                try:
                    parsed = pd.to_datetime(self.df[col], errors="raise", infer_datetime_format=True)
                    self.df[col] = parsed
                    converted += 1
                except Exception:
                    pass
        self.report["Date Columns Converted"] = converted

    def detect_outliers(self):
        numeric_columns = self.df.select_dtypes(include=np.number).columns
        total_outliers = 0
        outlier_cols = []

        for col in numeric_columns:
            Q1 = self.df[col].quantile(0.25)
            Q3 = self.df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower = Q1 - 1.5 * IQR
            upper = Q3 + 1.5 * IQR
            n = len(self.df[(self.df[col] < lower) | (self.df[col] > upper)])
            if n > 0:
                outlier_cols.append(col)
                total_outliers += n

        self.report["Outliers Detected"] = total_outliers
        self.report["Columns With Outliers"] = len(outlier_cols)

    def save_clean_dataset(self, filename):
        os.makedirs("cleaned", exist_ok=True)
        path = os.path.join("cleaned", filename)
        if filename.endswith(".csv"):
            self.df.to_csv(path, index=False)
        else:
            self.df.to_excel(path, index=False)
        return path

    def clean(self):
        self.dataset_info()
        self.remove_duplicates()
        self.handle_missing_values()
        self.remove_empty_columns()
        self.trim_spaces()
        self.standardize_column_names()
        self.convert_dates()
        self.detect_outliers()
        self.report["Rows After Cleaning"] = self.df.shape[0]
        return self.df, self.report
