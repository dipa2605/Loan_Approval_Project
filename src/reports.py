import os
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4

def generate_report(df):

    file_name = "reports/loan_analysis_report.pdf"

    doc = SimpleDocTemplate(
        file_name,
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    elements = []

    # Title
    elements.append(
        Paragraph(
            "Loan Approval & Banking Analysis",
            styles["Title"]
        )
    )

    elements.append(
        Spacer(1, 20)
    )

    elements.append(
        Paragraph(
            "Project Overview",
            styles["Heading2"]
        )
    )

    elements.append(
        Paragraph(
            "This report analyses loan applications, "
            "applicant income, loan amount, credit history "
            "and loan approval status.",
            styles["BodyText"]
        )
    )

    elements.append(
        Spacer(1, 15)
    )

    # Statistical Summary
    elements.append(
        Paragraph(
            "Statistical Summary",
            styles["Heading2"]
        )
    )

    summary = df.describe().round(2)

    data = [
        ["Statistic", "Applicant Income", "Loan Amount"]
    ]

    for index, row in summary.iterrows():

        data.append([
            index,
            round(row["ApplicantIncome"], 2),
            round(row["LoanAmount"], 2)
        ])

    table = Table(data)

    elements.append(table)

    elements.append(
        Spacer(1, 20)
    )

    # Business Insights
    elements.append(
        Paragraph(
            "Business Insights",
            styles["Heading2"]
        )
    )

    total_applications = len(df)

    approved_loans = (
        df["Loan_Status"] == "Y"
    ).sum()

    rejected_loans = (
        df["Loan_Status"] == "N"
    ).sum()

    approval_rate = (
        approved_loans / total_applications
    ) * 100

    insights = f"""
    Total Applications: {total_applications}<br/>
    Approved Loans: {approved_loans}<br/>
    Rejected Loans: {rejected_loans}<br/>
    Approval Rate: {approval_rate:.2f}%<br/>
    Average Applicant Income:
    {df["ApplicantIncome"].mean():.2f}<br/>
    Average Loan Amount:
    {df["LoanAmount"].mean():.2f}
    """

    elements.append(
        Paragraph(
            insights,
            styles["BodyText"]
        )
    )

    elements.append(
        Spacer(1, 20)
    )

    # Final Recommendations
    elements.append(
        Paragraph(
            "Final Recommendations",
            styles["Heading2"]
        )
    )

    recommendations = """
    1. Analyse credit history carefully.<br/>
    2. Perform additional verification for high loan amounts.<br/>
    3. Automate low-risk loan approvals.<br/>
    4. Use data-driven risk assessment.
    """

    elements.append(
        Paragraph(
            recommendations,
            styles["BodyText"]
        )
    )

    # Build PDF
    doc.build(elements)

    print(
        "PDF Report Generated Successfully"
    )
