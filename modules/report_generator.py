"""
InsightForge - PDF Report Generator
Professional PDF with summary, cleaning report, statistics, insights
"""

from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from datetime import datetime
import os


class PDFReportGenerator:

    def __init__(self, filename, summary, cleaning_report, statistics, insights):
        self.filename = filename
        self.summary = summary
        self.cleaning_report = cleaning_report
        self.statistics = statistics
        self.insights = insights
        os.makedirs("reports", exist_ok=True)
        self.output_path = os.path.join("reports", filename)

    def _heading(self, text, styles):
        return Paragraph(f"<b>{text}</b>", styles["Heading2"])

    def add_title(self, elements, styles):
        title_style = ParagraphStyle(
            "CustomTitle",
            parent=styles["Title"],
            fontSize=22,
            textColor=colors.HexColor("#1e3a8a"),
            spaceAfter=4,
        )
        elements.append(Paragraph("InsightForge Analytics Report", title_style))
        elements.append(Paragraph(
            f"Generated: {datetime.now().strftime('%B %d, %Y  %H:%M:%S')}",
            styles["Normal"]
        ))
        elements.append(HRFlowable(width="100%", thickness=2,
                                   color=colors.HexColor("#2563eb")))
        elements.append(Spacer(1, 16))

    def _make_table(self, data, header_color):
        t = Table(data, colWidths=[2.8 * inch, 3.2 * inch])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), header_color),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, 0), 11),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1),
             [colors.whitesmoke, colors.white]),
            ("FONTSIZE", (0, 1), (-1, -1), 10),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ]))
        return t

    def add_summary(self, elements, styles):
        elements.append(self._heading("📋 Dataset Summary", styles))
        elements.append(Spacer(1, 6))
        data = [["Metric", "Value"]] + [[str(k), str(v)]
                                         for k, v in self.summary.items()]
        elements.append(self._make_table(data, colors.HexColor("#1e3a8a")))
        elements.append(Spacer(1, 20))

    def add_cleaning_report(self, elements, styles):
        elements.append(self._heading("🧹 Data Cleaning Report", styles))
        elements.append(Spacer(1, 6))
        data = [["Cleaning Action", "Result"]] + [
            [str(k), str(v)] for k, v in self.cleaning_report.items()
        ]
        elements.append(self._make_table(data, colors.HexColor("#16a34a")))
        elements.append(Spacer(1, 20))

    def add_statistics(self, elements, styles):
        elements.append(self._heading("📊 Descriptive Statistics", styles))
        elements.append(Spacer(1, 6))
        for column, values in list(self.statistics.items())[:10]:
            elements.append(Paragraph(f"<b>{column}</b>", styles["Heading3"]))
            data = [["Metric", "Value"]] + [[str(k), str(v)]
                                             for k, v in values.items()]
            elements.append(self._make_table(data, colors.HexColor("#0369a1")))
            elements.append(Spacer(1, 12))

    def add_insights(self, elements, styles):
        elements.append(self._heading("💡 Business Insights & Action Items", styles))
        elements.append(Spacer(1, 6))
        if isinstance(self.insights, list) and self.insights:
            for item in self.insights:
                text = item["text"] if isinstance(item, dict) else str(item)
                bullet = Paragraph(f"• {text}", styles["BodyText"])
                elements.append(bullet)
                elements.append(Spacer(1, 5))

    def generate(self):
        doc = SimpleDocTemplate(
            self.output_path,
            pagesize=letter,
            leftMargin=0.75 * inch,
            rightMargin=0.75 * inch,
            topMargin=0.75 * inch,
            bottomMargin=0.75 * inch,
        )
        styles = getSampleStyleSheet()
        elements = []
        self.add_title(elements, styles)
        self.add_summary(elements, styles)
        self.add_cleaning_report(elements, styles)
        self.add_statistics(elements, styles)
        self.add_insights(elements, styles)
        doc.build(elements)
        return self.output_path
