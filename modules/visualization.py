"""
InsightForge - Visualization Module
Charts: Histogram, Box Plot, Bar, Pie, Scatter, Line, Correlation Heatmap
"""

import os
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


class Visualizer:

    def __init__(self, dataframe):
        self.df = dataframe.copy()
        self.chart_folder = "charts"
        os.makedirs(self.chart_folder, exist_ok=True)

    def numeric_columns(self):
        return list(self.df.select_dtypes(include="number").columns)

    def categorical_columns(self):
        return list(self.df.select_dtypes(exclude="number").columns)

    # ── Univariate: Histogram ──────────────────────────────────────────────────

    def histogram(self, column):
        fig = px.histogram(
            self.df, x=column,
            title=f"Distribution of {column}",
            color_discrete_sequence=["#2563eb"],
            marginal="box",
            nbins=40,
        )
        fig.update_layout(
            template="plotly_white",
            title_font_size=18,
            bargap=0.05,
        )
        path = os.path.join(self.chart_folder, f"{column}_histogram.html")
        fig.write_html(path, include_plotlyjs="cdn")
        return path

    # ── Univariate: Box Plot ───────────────────────────────────────────────────

    def boxplot(self, column):
        fig = px.box(
            self.df, y=column,
            title=f"Box Plot of {column}",
            color_discrete_sequence=["#f97316"],
            points="outliers",
        )
        fig.update_layout(template="plotly_white", title_font_size=18)
        path = os.path.join(self.chart_folder, f"{column}_boxplot.html")
        fig.write_html(path, include_plotlyjs="cdn")
        return path

    # ── Categorical: Bar Chart ─────────────────────────────────────────────────

    def bar_chart(self, column):
        counts = self.df[column].value_counts().head(15).reset_index()
        counts.columns = [column, "Count"]
        fig = px.bar(
            counts, x=column, y="Count",
            title=f"Top Values in {column}",
            color="Count",
            color_continuous_scale="Blues",
            text="Count",
        )
        fig.update_traces(textposition="outside")
        fig.update_layout(template="plotly_white", title_font_size=18)
        path = os.path.join(self.chart_folder, f"{column}_bar.html")
        fig.write_html(path, include_plotlyjs="cdn")
        return path

    # ── Categorical: Pie Chart ─────────────────────────────────────────────────

    def pie_chart(self, column):
        counts = self.df[column].value_counts().head(10)
        fig = px.pie(
            names=counts.index,
            values=counts.values,
            title=f"{column} – Share Breakdown",
            hole=0.4,
        )
        fig.update_traces(textposition="inside", textinfo="percent+label")
        fig.update_layout(title_font_size=18)
        path = os.path.join(self.chart_folder, f"{column}_pie.html")
        fig.write_html(path, include_plotlyjs="cdn")
        return path

    # ── Bivariate: Scatter Plot ────────────────────────────────────────────────

    def scatter_plot(self, x, y, color_col=None):
        # Use OLS trendline only if statsmodels is installed
        try:
            import statsmodels  # noqa: F401
            trendline = "ols"
        except ImportError:
            trendline = None

        fig = px.scatter(
            self.df, x=x, y=y,
            color=color_col,
            title=f"Scatter: {x} vs {y}",
            trendline=trendline,
            opacity=0.7,
        )
        fig.update_layout(template="plotly_white", title_font_size=18)
        path = os.path.join(self.chart_folder, f"{x}_{y}_scatter.html")
        fig.write_html(path, include_plotlyjs="cdn")
        return path

    # ── Bivariate: Line Chart ─────────────────────────────────────────────────

    def line_chart(self, x, y):
        fig = px.line(
            self.df.sort_values(by=x), x=x, y=y,
            title=f"{y} over {x}",
            markers=True,
        )
        fig.update_layout(template="plotly_white", title_font_size=18)
        path = os.path.join(self.chart_folder, f"{x}_{y}_line.html")
        fig.write_html(path, include_plotlyjs="cdn")
        return path

    # ── Correlation Heatmap ────────────────────────────────────────────────────

    def correlation_heatmap(self):
        numeric = self.df.select_dtypes(include="number")
        if numeric.shape[1] < 2:
            return None
        corr = numeric.corr().round(2)
        fig = go.Figure(data=go.Heatmap(
            z=corr.values,
            x=list(corr.columns),
            y=list(corr.columns),
            colorscale="RdBu",
            zmid=0,
            text=corr.values,
            texttemplate="%{text}",
            hoverongaps=False,
        ))
        fig.update_layout(
            title="Correlation Heatmap",
            title_font_size=18,
            xaxis_tickangle=-45,
        )
        path = os.path.join(self.chart_folder, "correlation_heatmap.html")
        fig.write_html(path, include_plotlyjs="cdn")
        return path

    # ── Multi-column Histogram Dashboard ──────────────────────────────────────

    def multi_histogram(self):
        numeric = self.numeric_columns()[:6]
        if not numeric:
            return None
        cols = min(3, len(numeric))
        rows = (len(numeric) + cols - 1) // cols
        fig = make_subplots(rows=rows, cols=cols,
                            subplot_titles=[f"Histogram: {c}" for c in numeric])
        for i, col in enumerate(numeric):
            r, c = divmod(i, cols)
            trace = go.Histogram(x=self.df[col], name=col,
                                 marker_color="#2563eb", opacity=0.8)
            fig.add_trace(trace, row=r + 1, col=c + 1)
        fig.update_layout(
            title_text="Numeric Column Distributions",
            showlegend=False,
            height=300 * rows,
            template="plotly_white",
        )
        path = os.path.join(self.chart_folder, "multi_histogram.html")
        fig.write_html(path, include_plotlyjs="cdn")
        return path

    # ── Generate All ──────────────────────────────────────────────────────────

    def generate_all(self):
        generated = {}
        numeric = self.numeric_columns()
        categorical = self.categorical_columns()

        # Histogram + Box (first 2 numeric columns)
        if numeric:
            generated["histogram"] = self.histogram(numeric[0])
            generated["boxplot"] = self.boxplot(numeric[0])

        # Scatter + Line (first pair)
        if len(numeric) >= 2:
            generated["scatter"] = self.scatter_plot(numeric[0], numeric[1])
            generated["line"] = self.line_chart(numeric[0], numeric[1])

        # Heatmap
        if len(numeric) >= 2:
            generated["heatmap"] = self.correlation_heatmap()

        # Bar + Pie (first 2 categorical)
        if categorical:
            generated["bar"] = self.bar_chart(categorical[0])
            generated["pie"] = self.pie_chart(categorical[0])

        # Multi histogram overview
        if numeric:
            generated["multi_histogram"] = self.multi_histogram()

        return generated
