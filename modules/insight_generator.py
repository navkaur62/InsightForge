"""
InsightForge - Business Insight Generator
Generates 5+ major business takeaways and action items from any dataset
"""

import pandas as pd
import numpy as np


class InsightGenerator:

    def __init__(self, dataframe):
        self.df = dataframe.copy()
        self.insights = []

    def _add(self, text, category="General"):
        self.insights.append({"text": text, "category": category})

    # ── 1. Dataset Overview ────────────────────────────────────────────────────

    def dataset_overview(self):
        rows, cols = self.df.shape
        mem = round(self.df.memory_usage(deep=True).sum() / 1024 / 1024, 2)
        self._add(
            f"Dataset contains {rows:,} records across {cols} attributes, "
            f"using {mem} MB of memory.",
            "Overview"
        )

    # ── 2. Data Quality ────────────────────────────────────────────────────────

    def data_quality(self):
        missing = self.df.isnull().sum().sum()
        total_cells = self.df.shape[0] * self.df.shape[1]
        pct = round(missing / total_cells * 100, 2) if total_cells > 0 else 0
        if missing == 0:
            self._add("✅ Data quality is excellent – zero missing values detected.", "Quality")
        elif pct < 5:
            self._add(
                f"⚠️ {missing:,} missing values ({pct}% of all cells) – low impact on analysis.",
                "Quality"
            )
        else:
            most_missing = self.df.isnull().sum().idxmax()
            self._add(
                f"🚨 {missing:,} missing values ({pct}% of cells). "
                f"Column '{most_missing}' is most affected. Consider imputation or removal.",
                "Quality"
            )

    # ── 3. Duplicate Detection ─────────────────────────────────────────────────

    def duplicate_analysis(self):
        dups = self.df.duplicated().sum()
        pct = round(dups / len(self.df) * 100, 2) if len(self.df) > 0 else 0
        if dups == 0:
            self._add("✅ No duplicate rows found – dataset integrity is maintained.", "Quality")
        else:
            self._add(
                f"⚠️ {dups:,} duplicate rows ({pct}%) detected. "
                "Removing them is recommended before modeling.",
                "Quality"
            )

    # ── 4. Numeric Insights ────────────────────────────────────────────────────

    def numeric_insights(self):
        numeric = self.df.select_dtypes(include=np.number)
        if numeric.empty:
            return
        for col in numeric.columns[:5]:
            mean = numeric[col].mean()
            std = numeric[col].std()
            skew = numeric[col].skew()
            skew_text = (
                "right-skewed (long tail of high values)"
                if skew > 0.5
                else "left-skewed (outliers on the low end)"
                if skew < -0.5
                else "approximately normally distributed"
            )
            self._add(
                f"📊 '{col}': Mean = {mean:.2f}, Std = {std:.2f}. "
                f"Distribution is {skew_text}.",
                "Descriptive"
            )

    # ── 5. Variance / Spread Analysis ────────────────────────────────────────

    def variance_analysis(self):
        numeric = self.df.select_dtypes(include=np.number)
        if numeric.empty:
            return
        variance = numeric.var().sort_values(ascending=False)
        top_col = variance.index[0]
        self._add(
            f"📈 '{top_col}' shows the highest variability (σ² = {variance.iloc[0]:.2f}). "
            "High variance may indicate important business drivers or outliers.",
            "Analysis"
        )

    # ── 6. Correlation Insight ─────────────────────────────────────────────────

    def correlation_analysis(self):
        numeric = self.df.select_dtypes(include=np.number)
        if len(numeric.columns) < 2:
            return
        corr = numeric.corr()
        corr_abs = corr.abs()
        # Copy to a writable array before modifying diagonal (NumPy read-only fix)
        corr_abs_arr = corr_abs.values.copy()
        np.fill_diagonal(corr_abs_arr, 0)
        corr_abs = pd.DataFrame(corr_abs_arr, index=corr_abs.index, columns=corr_abs.columns)
        strongest_pair = corr_abs.stack().idxmax()
        value = corr.loc[strongest_pair]
        direction = "positive" if value > 0 else "negative"
        strength = (
            "strong" if abs(value) > 0.7
            else "moderate" if abs(value) > 0.4
            else "weak"
        )
        self._add(
            f"🔗 Strongest correlation: '{strongest_pair[0]}' ↔ '{strongest_pair[1]}' "
            f"(r = {value:.2f}) – {strength} {direction} relationship. "
            "This pair is a good candidate for predictive modeling.",
            "Correlation"
        )

    # ── 7. Categorical Insights ────────────────────────────────────────────────

    def categorical_insights(self):
        categorical = self.df.select_dtypes(exclude=np.number)
        if categorical.empty:
            return
        for col in categorical.columns[:3]:
            vc = self.df[col].value_counts()
            if vc.empty:
                continue
            top_val = vc.index[0]
            top_pct = round(vc.iloc[0] / len(self.df) * 100, 1)
            unique = self.df[col].nunique()
            self._add(
                f"🏷️ '{col}': {unique} unique categories. "
                f"Dominant value = '{top_val}' ({top_pct}% of records).",
                "Categorical"
            )

    # ── 8. Outlier Summary ─────────────────────────────────────────────────────

    def outlier_summary(self):
        numeric = self.df.select_dtypes(include=np.number)
        if numeric.empty:
            return
        total = 0
        worst_col, worst_n = None, 0
        for col in numeric.columns:
            Q1 = numeric[col].quantile(0.25)
            Q3 = numeric[col].quantile(0.75)
            IQR = Q3 - Q1
            n = int(((numeric[col] < Q1 - 1.5 * IQR) | (numeric[col] > Q3 + 1.5 * IQR)).sum())
            total += n
            if n > worst_n:
                worst_n, worst_col = n, col
        if total == 0:
            self._add("✅ No outliers detected via IQR method.", "Quality")
        else:
            self._add(
                f"⚠️ {total:,} outlier values detected across numeric columns. "
                f"'{worst_col}' has the most ({worst_n:,}). "
                "Consider capping or log-transforming before modeling.",
                "Outliers"
            )

    # ── 9. Action Items ────────────────────────────────────────────────────────

    def action_items(self):
        numeric = self.df.select_dtypes(include=np.number)
        categorical = self.df.select_dtypes(exclude=np.number)

        if not numeric.empty and numeric.skew().abs().max() > 1:
            self._add(
                "💡 Action: Apply log or square-root transformation to highly skewed numeric columns "
                "before building ML models.",
                "Action"
            )
        if not categorical.empty:
            high_card = [c for c in categorical.columns if self.df[c].nunique() > 20]
            if high_card:
                self._add(
                    f"💡 Action: Columns {high_card[:3]} have high cardinality (>20 categories). "
                    "Consider grouping rare categories or using target encoding.",
                    "Action"
                )
        self._add(
            "💡 Action: Visualize feature importance after building a baseline model "
            "to identify top business drivers.",
            "Action"
        )
        self._add(
            "💡 Action: Monitor the correlation structure over time — shifts may indicate "
            "data drift or changing business conditions.",
            "Action"
        )

    # ── Generate All ──────────────────────────────────────────────────────────

    def generate(self):
        self.dataset_overview()
        self.data_quality()
        self.duplicate_analysis()
        self.numeric_insights()
        self.variance_analysis()
        self.correlation_analysis()
        self.categorical_insights()
        self.outlier_summary()
        self.action_items()
        return self.insights
