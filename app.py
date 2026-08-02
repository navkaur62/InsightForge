"""
InsightForge v3.0 - Enhanced Data Analytics Dashboard
"""

import os
import zipfile
from datetime import datetime

import pandas as pd

from flask import (
    Flask, render_template, request,
    redirect, url_for, flash, send_file, jsonify, abort
)
from werkzeug.utils import secure_filename

from modules.data_cleaner import DataCleaner
from modules.statistics import StatisticsGenerator
from modules.visualization import Visualizer
from modules.insight_generator import InsightGenerator
from modules.report_generator import PDFReportGenerator

app = Flask(__name__)
app.secret_key = "InsightForge_v3_SecretKey_2026"

UPLOAD_FOLDER = "uploads"
CLEAN_FOLDER  = "cleaned"
REPORT_FOLDER = "reports"
CHART_FOLDER  = "charts"

for folder in [UPLOAD_FOLDER, CLEAN_FOLDER, REPORT_FOLDER, CHART_FOLDER]:
    os.makedirs(folder, exist_ok=True)

ALLOWED_EXTENSIONS = {"csv", "xlsx", "xls"}

state = {
    "cleaned_path": "", "pdf_path": "", "charts": {},
    "summary": {}, "statistics": {}, "cat_statistics": {},
    "missing": {}, "datatypes": {}, "cleaning": {},
    "correlation": None, "insights": [], "filename": "",
    "columns": [], "numeric_cols": [], "categorical_cols": [],
}


def allowed_file(fn):
    return "." in fn and fn.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def clear_old_files():
    for folder in [UPLOAD_FOLDER, CLEAN_FOLDER, REPORT_FOLDER, CHART_FOLDER]:
        if os.path.exists(folder):
            for f in os.listdir(folder):
                try:
                    p = os.path.join(folder, f)
                    if os.path.isfile(p):
                        os.remove(p)
                except Exception:
                    pass


# ── Serve chart HTML files ─────────────────────────────────────────────────────
@app.route("/charts/<path:filename>")
def serve_chart(filename):
    chart_path = os.path.join(CHART_FOLDER, filename)
    if not os.path.exists(chart_path):
        abort(404)
    return send_file(chart_path)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/reset")
def reset():
    global state
    state = {
        "cleaned_path": "", "pdf_path": "", "charts": {},
        "summary": {}, "statistics": {}, "cat_statistics": {},
        "missing": {}, "datatypes": {}, "cleaning": {},
        "correlation": None, "insights": [], "filename": "",
        "columns": [], "numeric_cols": [], "categorical_cols": [],
    }
    flash("Dashboard reset successfully.", "info")
    return redirect(url_for("home"))


@app.route("/upload", methods=["POST"])
def upload_dataset():
    clear_old_files()

    if "file" not in request.files:
        flash("Please select a file to upload.", "danger")
        return redirect(url_for("home"))

    file = request.files["file"]
    if file.filename == "":
        flash("No file selected.", "danger")
        return redirect(url_for("home"))

    if not allowed_file(file.filename):
        flash("Only CSV and Excel (.xlsx, .xls) files are supported.", "danger")
        return redirect(url_for("home"))

    filename = secure_filename(file.filename)
    upload_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(upload_path)

    try:
        df = pd.read_csv(upload_path) if filename.lower().endswith(".csv") else pd.read_excel(upload_path)
    except Exception as e:
        flash(f"Unable to read dataset: {e}", "danger")
        return redirect(url_for("home"))

    # Clean
    cleaner = DataCleaner(df)
    clean_df, cleaning_report = cleaner.clean()
    cleaned_path = cleaner.save_clean_dataset(filename)

    # Stats
    stats_gen      = StatisticsGenerator(clean_df)
    summary        = stats_gen.dataset_summary()
    statistics     = stats_gen.numerical_statistics()
    cat_statistics = stats_gen.categorical_statistics()
    missing        = stats_gen.missing_values()
    datatypes      = {col: str(dt) for col, dt in clean_df.dtypes.items()}

    corr_matrix = stats_gen.correlation_matrix()
    correlation = (
        corr_matrix.round(2)
        .to_html(classes="corr-table", border=0)
        if not corr_matrix.empty else None
    )

    # Insights
    insights = InsightGenerator(clean_df).generate()

    # Charts — store only the filename part so route works
    visual = Visualizer(clean_df)
    raw_charts = visual.generate_all()
    charts = {k: os.path.basename(v) for k, v in raw_charts.items() if v}

    # PDF
    pdf_name = "InsightForge_Report.pdf"
    PDFReportGenerator(pdf_name, summary, cleaning_report, statistics, insights).generate()

    state.update({
        "cleaned_path": cleaned_path,
        "pdf_path": os.path.join(REPORT_FOLDER, pdf_name),
        "charts": charts,
        "summary": summary,
        "statistics": statistics,
        "cat_statistics": cat_statistics,
        "missing": missing,
        "datatypes": datatypes,
        "cleaning": cleaning_report,
        "correlation": correlation,
        "insights": insights,
        "filename": filename,
        "columns": list(clean_df.columns),
        "numeric_cols": stats_gen.numeric_columns(),
        "categorical_cols": stats_gen.categorical_columns(),
    })

    return redirect(url_for("dashboard"))


@app.route("/dashboard")
def dashboard():
    if not state["summary"]:
        flash("Please upload a dataset first.", "warning")
        return redirect(url_for("home"))
    return render_template("dashboard.html", **{k: state[k] for k in state},
                           cleaning_report=state["cleaning"])


@app.route("/download-cleaned")
def download_cleaned():
    p = state.get("cleaned_path", "")
    if p and os.path.exists(p):
        return send_file(p, as_attachment=True)
    flash("No cleaned dataset available.", "warning")
    return redirect(url_for("home"))


@app.route("/download-report")
def download_report():
    p = state.get("pdf_path", "")
    if p and os.path.exists(p):
        return send_file(p, as_attachment=True)
    flash("No PDF report available.", "warning")
    return redirect(url_for("home"))


@app.route("/download-charts")
def download_charts():
    zip_path = os.path.join(REPORT_FOLDER, "InsightForge_Charts.zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in os.listdir(CHART_FOLDER):
            fp = os.path.join(CHART_FOLDER, f)
            if os.path.isfile(fp):
                zf.write(fp, arcname=f)
    return send_file(zip_path, as_attachment=True)


@app.route("/health")
def health():
    return jsonify({"status": "ok", "version": "3.0.0", "ts": datetime.now().isoformat()})


@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404

@app.errorhandler(500)
def server_error(e):
    return render_template("500.html"), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
