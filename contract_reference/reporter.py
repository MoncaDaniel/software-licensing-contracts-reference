"""PDF report generation. The disclaimer is rendered on every report and is
not optional -- see DISCLAIMER.md.
"""

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from .models import ContractReport
from .negotiation_framework import NegotiationFramework


class PDFReporter:
    """Generates a professional PDF contract-guidance report."""

    def __init__(self):
        styles = getSampleStyleSheet()
        self.title_style = ParagraphStyle(
            "ReportTitle", parent=styles["Title"], fontSize=18, spaceAfter=6
        )
        self.subtitle_style = ParagraphStyle(
            "ReportSubtitle", parent=styles["Normal"], fontSize=11, textColor=colors.grey,
            spaceAfter=14,
        )
        self.disclaimer_style = ParagraphStyle(
            "Disclaimer", parent=styles["Normal"], fontSize=9, textColor=colors.HexColor("#7a1f1f"),
            borderColor=colors.HexColor("#7a1f1f"), borderWidth=0.5, borderPadding=6,
            spaceAfter=16, backColor=colors.HexColor("#fdf0f0"),
        )
        self.warning_style = ParagraphStyle(
            "Warning", parent=styles["Normal"], fontSize=9, textColor=colors.HexColor("#7a4a00"),
            borderColor=colors.HexColor("#7a4a00"), borderWidth=0.5, borderPadding=6,
            spaceAfter=8, backColor=colors.HexColor("#fff6e6"),
        )
        self.heading_style = ParagraphStyle(
            "SectionHeading", parent=styles["Heading2"], spaceBefore=14, spaceAfter=6
        )
        self.body_style = styles["Normal"]
        self.footer_style = ParagraphStyle(
            "Footer", parent=styles["Normal"], fontSize=8, textColor=colors.grey
        )
        self._negotiation = NegotiationFramework()

    def generate_report(self, contract_report: ContractReport, output_path: str) -> str:
        doc = SimpleDocTemplate(
            output_path, pagesize=A4,
            leftMargin=2 * cm, rightMargin=2 * cm, topMargin=2 * cm, bottomMargin=2 * cm,
        )
        story = []

        story.append(Paragraph("Software Licensing Contract Reference Report", self.title_style))
        story.append(Paragraph("Contract guidance and gap identification -- not a legal opinion", self.subtitle_style))
        story.append(Paragraph(f"<b>DISCLAIMER:</b> {contract_report.disclaimer}", self.disclaimer_style))

        context = contract_report.context
        story.append(Paragraph("Contract Summary", self.heading_style))
        story.append(
            Paragraph(
                f"Perspective: {contract_report.contract_type or '-'}<br/>"
                f"Product: {context.product_name if context else '-'}<br/>"
                f"Software Type: {context.software_type if context else '-'}<br/>"
                f"Licensing Model: {context.licensing_model if context else '-'}<br/>"
                f"Customer Type: {context.customer_type if context else '-'}",
                self.body_style,
            )
        )

        if contract_report.regulatory_timeline_warnings:
            story.append(Spacer(1, 6))
            story.append(Paragraph("Critical Timelines", self.heading_style))
            for warning in contract_report.regulatory_timeline_warnings:
                story.append(Paragraph(warning, self.warning_style))

        if contract_report.critical_flags:
            story.append(Spacer(1, 6))
            story.append(Paragraph("Critical Issues", self.heading_style))
            for flag in contract_report.critical_flags:
                story.append(Paragraph(f"- {flag}", self.warning_style))

        story.append(Spacer(1, 6))
        story.append(Paragraph("Contract Requirements Checklist", self.heading_style))
        req_data = [["Category", "Clause", "Difficulty", "Action"]]
        for req in contract_report.requirements:
            action = self._negotiation.classify_requirement(req)
            req_data.append([req.category, req.clause_name, req.negotiation_difficulty, action])
        story.append(self._table(req_data, col_widths=[2.5 * cm, 6 * cm, 2.5 * cm, 3 * cm], header=True))

        escrow = contract_report.escrow_assessment
        if escrow and escrow.needed:
            story.append(Spacer(1, 8))
            story.append(Paragraph("Escrow Assessment", self.heading_style))
            story.append(
                Paragraph(
                    f"Escrow recommended: Yes<br/>"
                    f"Reason: {escrow.reason}<br/>"
                    f"Escrow type: {escrow.escrow_type}<br/>"
                    f"Estimated annual cost: ${escrow.estimated_annual_cost:,} "
                    f"(market heuristic, not a verified figure)<br/>"
                    f"Agent recommendation: {escrow.agent_recommendation}",
                    self.body_style,
                )
            )

        vendor = contract_report.vendor_assessment
        if vendor:
            story.append(Spacer(1, 8))
            story.append(Paragraph("Vendor Risk Assessment", self.heading_style))
            story.append(
                Paragraph(
                    f"Vendor: {vendor.vendor_name}<br/>"
                    f"Risk score: {vendor.risk_score}/10<br/>"
                    f"Financial health: {vendor.financial_health}<br/>"
                    f"Escrow likelihood: {vendor.escrow_likelihood}<br/>"
                    f"Recommendation: {vendor.escrow_recommendation}",
                    self.body_style,
                )
            )

        if contract_report.next_steps:
            story.append(Spacer(1, 8))
            story.append(Paragraph("Next Steps", self.heading_style))
            for step in contract_report.next_steps:
                story.append(Paragraph(f"- {step}", self.body_style))

        story.append(Spacer(1, 0.5 * cm))
        story.append(
            Paragraph(
                "For questions about this report, consult qualified legal counsel. "
                "This tool does not provide legal advice.",
                self.footer_style,
            )
        )

        doc.build(story)
        return output_path

    def _table(self, data, col_widths=None, header=False):
        table = Table(data, colWidths=col_widths)
        style = [
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ]
        if header:
            style.append(("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f3a5f")))
            style.append(("TEXTCOLOR", (0, 0), (-1, 0), colors.white))
            style.append(("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"))
        table.setStyle(TableStyle(style))
        return table
