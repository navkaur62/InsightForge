<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Inter&weight=800&size=32&pause=1000&color=6C63FF&center=true&vCenter=true&width=600&lines=InsightForge+Analytics;Dataset+Analysis+%26+Reporting;Explore.+Understand.+Communicate." alt="InsightForge" />

<br/>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=for-the-badge&logo=flask&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.2-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-5.20-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

<br/>

> A full-stack web application that transforms any CSV or Excel dataset into a complete analytics report — cleaning, statistics, interactive charts, business insights, and a downloadable PDF — in seconds.

<br/>

---

</div>

## 📌 Table of Contents

- [✨ Features](#-features)
- [🖥️ Tech Stack](#️-tech-stack)
- [📸 Dashboard Preview](#-dashboard-preview)
- [🚀 Quick Start](#-quick-start)
- [📁 Project Structure](#-project-structure)
- [📊 How It Works](#-how-it-works)
- [📥 Downloads](#-downloads)
- [🔧 Configuration](#-configuration)
- [📤 GitHub Upload Guide](#-github-upload-guide)
- [👩‍💻 Author](#-author)

---

## ✨ Features

<table>
<tr>
<td width="50%">

### 🧹 Data Cleaning
- Remove duplicate rows automatically
- Fill missing values (median for numeric, mode for categorical)
- Trim whitespace from all string columns
- Standardize column names (lowercase + underscores)
- Auto-detect & convert date columns
- IQR-based outlier detection

</td>
<td width="50%">

### 📊 Descriptive Statistics
- **13 metrics** per numeric column:
  Count, Mean, Median, Mode, Std Dev, Variance,
  Min, Max, Range, Skewness, Kurtosis, Q1, Q3, IQR
- Categorical column summary (unique values, most frequent, missing)
- Pearson Correlation Matrix

</td>
</tr>
<tr>
<td width="50%">

### 📈 8 Interactive Chart Types
| Chart | Purpose |
|---|---|
| Histogram | Distribution + marginal box |
| Box Plot | Spread & outliers |
| Bar Chart | Category frequencies |
| Pie Chart | Share breakdown |
| Scatter Plot | Variable relationships |
| Line Chart | Trends over time |
| Heatmap | Correlation strength |
| Overview | All numeric columns |

</td>
<td width="50%">

### 💡 Business Insights Engine
- **5+ auto-generated insights** categorized as:
  - 📋 Overview · 🛡️ Quality · 📊 Descriptive
  - 🔗 Correlation · 🏷️ Categorical · ⚠️ Outliers · 💡 Action
- Insight filter by category
- Actionable recommendations for modeling & analysis

</td>
</tr>
<tr>
<td width="50%">

### 🎛️ Interactive Dashboard
- Drag-and-drop file upload with live preview
- Animated loading overlay with progress messages
- Column filter on statistics table
- Chart tab switcher (8 charts)
- Insight category filter buttons
- Back-to-top navigation

</td>
<td width="50%">

### 📥 One-Click Downloads
- ⬇️ **Cleaned CSV** — cleaned version of your dataset
- ⬇️ **PDF Report** — professional analytics report
- ⬇️ **Charts ZIP** — all 8 interactive HTML charts

</td>
</tr>
</table>

---

## 🖥️ Tech Stack

<div align="center">

| Layer | Technology | Purpose |
|---|---|---|
| **Backend** | Python 3.10+, Flask 3.0 | Web framework & routing |
| **Data Analysis** | Pandas 2.2, NumPy 1.26 | Data cleaning & statistics |
| **Visualization** | Plotly Express / Graph Objects | Interactive HTML charts |
| **PDF Generation** | ReportLab 4.1 | Professional PDF reports |
| **Frontend** | Bootstrap Icons, Vanilla JS | Dark glassmorphism UI |
| **Version Control** | Git / GitHub | Source code management |

</div>

---

## 📸 Dashboard Preview

```
┌──────────────────────────────────────────────────────────────────────┐
│  🔷 InsightForge        hotel_booking.csv   📥 CSV  📄 PDF  📦 ZIP │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  📋 Dataset Overview                                                 │
│  ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐               │
│  │119k  │ │  32  │ │  0   │ │  4   │ │  28  │ │0.5MB │               │
│  │Rows  │ │Cols  │ │Miss  │ │Num   │ │Cat   │ │Mem   │               │
│  └──────┘ └──────┘ └──────┘ └──────┘ └──────┘ └──────┘               │
│                                                                      │
│  🧹 Cleaning Report                                                 │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐                │
│  │    0     │ │   488    │ │   Yes    │ │   17     │                │
│  │Dupes Out │ │Miss Fill │ │Whitespace│ │ Outliers │                │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘                │
│                                                                     │
│  📈 Interactive Charts                                             │
│  [Histogram] [Box Plot] [Bar] [Pie] [Scatter] [Line] [Heatmap]      │
│  ┌─────────────────────────────────────────────────────────┐        │
│  │                  📊 Plotly Chart Area                   │       │
│  │              (Interactive, Zoomable, Hoverable)         │       │
│  └─────────────────────────────────────────────────────────┘       │
│                                                                    │
│  💡 Business Insights    [All] [Quality] [Action] [Correlation]    │
│  ├─ 📋 Dataset contains 119,390 records across 32 attributes       │
│  ├─ ✅ Data quality is excellent – zero missing values             │
│  ├─ 🔗 Strongest correlation: stays_weekend ↔ stays_week           │
│  └─ 💡 Action: Apply log transform to highly skewed columns        │
└─────────────────────────────────────────────────────────────────────
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)
- Git

### Step 1 — Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/InsightForge.git
cd InsightForge
```

### Step 2 — Create a virtual environment
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3 — Install all dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Run the application
```bash
python app.py
```

### Step 5 — Open in browser
```
http://localhost:5000
```

> 💡 **Tip:** The app accepts CSV, XLSX, and XLS files. Try it with any public dataset from [Kaggle](https://www.kaggle.com/datasets) or [data.gov](https://data.gov).

---

## 📁 Project Structure

```
InsightForge/
│
├── 📄 app.py                     # Flask app, all routes, global state
├── 📄 requirements.txt           # Python dependencies
├── 📄 README.md                  # This file
├── 📄 .gitignore                 # Git ignore rules
│
├── 📦 modules/
│   ├── __init__.py
│   ├── data_cleaner.py           # Full cleaning pipeline (7 steps)
│   ├── statistics.py             # 13-metric stats engine
│   ├── visualization.py          # 8 Plotly chart generators
│   ├── insight_generator.py      # Auto business insight engine
│   └── report_generator.py       # Professional PDF builder
│
├── 🎨 templates/
│   ├── index.html                # Landing page with drag-drop upload
│   ├── dashboard.html            # Full analytics dashboard
│   ├── 404.html                  # Custom 404 page
│   └── 500.html                  # Custom 500 page
│
└── 🖌️ static/
    ├── css/style.css             # Dark glassmorphism theme
    └── js/script.js              # Drag-drop, loading, interactivity

# Auto-created at runtime (excluded from Git):
# uploads/    ← user-uploaded files
# cleaned/    ← cleaned datasets
# reports/    ← generated PDFs
# charts/     ← generated Plotly HTML charts
```

---

## 📊 How It Works

```
User uploads CSV/Excel
        │
        ▼
┌─────────────────┐
│  Data Cleaning  │  → Remove duplicates, fill missing, trim,
│  (7 steps)      │    standardize names, detect outliers
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Statistics    │  → 13 metrics per numeric column,
│  (13 metrics)   │    categorical summary, correlation matrix
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Visualization  │  → 8 interactive Plotly charts saved as HTML
│  (8 charts)     │    served via /charts/<filename> route
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│    Insights     │  → 5+ auto-generated business takeaways
│   (5+ items)    │    categorized: Quality, Action, Correlation...
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   PDF Report    │  → Professional ReportLab PDF with all sections
└────────┬────────┘
         │
         ▼
    Dashboard rendered with all data + download buttons
```

---

## 📥 Downloads

Every analysis produces three downloadable outputs:

| Button | File | Contents |
|---|---|---|
| ⬇️ Cleaned CSV | `cleaned/<filename>.csv` | Deduplicated, imputed, standardized dataset |
| ⬇️ PDF Report | `InsightForge_Report.pdf` | Summary + cleaning log + statistics + insights |
| ⬇️ Charts ZIP | `InsightForge_Charts.zip` | All 8 interactive HTML chart files |

---

## 🔧 Configuration

All folder paths are set at the top of `app.py`:

```python
UPLOAD_FOLDER = "uploads"   # Uploaded raw files
CLEAN_FOLDER  = "cleaned"   # Cleaned datasets
REPORT_FOLDER = "reports"   # PDF reports
CHART_FOLDER  = "charts"    # Plotly HTML charts
```

Change `app.secret_key` before deploying to production:
```python
app.secret_key = "your-secure-random-key-here"
```

---

## 📤 GitHub Upload Guide

See the full step-by-step guide below in the **GitHub Upload** section.

---

## 👩‍💻 Author

<div align="center">

**Navdeep Kaur**


---

⭐ If this project helped you, please give it a star!

</div>
