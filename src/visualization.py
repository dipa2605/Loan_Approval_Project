import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create image folder automatically
os.makedirs("images",exist_ok=True)

# Applicant Income Histogram

def applicant_income_histogram(df):
    plt.figure(figsize=(8,5))
    sns.histplot(df['ApplicantIncome'], bins=30, kde=True)
    plt.title("Applicant Income Histogram")
    plt.xlabel("Applicant Income")
    plt.ylabel("Frequency")
    plt.savefig("images/applicant_income_histogram.png")
    plt.show()

#  Loan Amount Distribution
def loan_amount_distribution(df):
    plt.figure(figsize=(8,5))
    sns.histplot(df['LoanAmount'].dropna(), bins=30, kde=True)
    plt.title("Loan Amount Distribution")
    plt.xlabel("Loan Amount")
    plt.ylabel("Frequency")
    plt.savefig("images/loan_amount_distribution.png")
    plt.show()

#  Loan Status Count Plot
def loan_status_count(df):
    plt.figure(figsize=(6,4))
    sns.countplot(x='Loan_Status', data=df)
    plt.title("Loan Status Count")
    plt.xlabel("Loan Status")
    plt.ylabel("Count")
    plt.savefig("images/loan_status_count.png")
    plt.show()

#  Education Bar Chart
def education_bar_chart(df):
    plt.figure(figsize=(6,4))
    sns.countplot(x='Education', data=df)
    plt.title("Education Distribution")
    plt.xlabel("Education")
    plt.ylabel("Count")
    plt.savefig("images/education_bar_chart.png")
    plt.show()

#  Property Area Pie Chart
def property_area_pie(df):
    plt.figure(figsize=(6,6))
    df['Property_Area'].value_counts().plot(
        kind='pie',
        autopct='%1.1f%%'
    )
    plt.title("Property Area Distribution")
    plt.ylabel("")
    plt.savefig("images/property_area_pie.png")
    plt.show()

#  Credit History Analysis
def credit_history_analysis(df):
    plt.figure(figsize=(6,4))
    sns.countplot(x='Credit_History', hue='Loan_Status', data=df)
    plt.title("Credit History vs Loan Status")
    plt.xlabel("Credit History")
    plt.ylabel("Count")
    plt.savefig("images/credit_history_analysis.png")
    plt.show()

#  Loan Amount Box Plot
def loan_amount_boxplot(df):
    plt.figure(figsize=(8,5))
    sns.boxplot(y=df['LoanAmount'])
    plt.title("Loan Amount Box Plot")
    plt.ylabel("Loan Amount")
    plt.savefig("images/loan_amount_boxplot.png")
    plt.show()

# Scatter Plot (Income vs Loan Amount)
def income_loan_scatter(df):
    plt.figure(figsize=(8,5))
    sns.scatterplot(
        x='ApplicantIncome',
        y='LoanAmount',
        data=df
    )
    plt.title("Applicant Income vs Loan Amount")
    plt.xlabel("Applicant Income")
    plt.ylabel("Loan Amount")
    plt.savefig("images/income_loan_scatter.png")
    plt.show()

#  Correlation Heatmap
def correlation_heatmap(df):
    plt.figure(figsize=(8,6))
    sns.heatmap(
        df.corr(numeric_only=True),
        annot=True,
        cmap='coolwarm'
    )
    plt.title("Correlation Heatmap")
    plt.savefig("images/correlation_heatmap.png")
    plt.show()

#  Pair Plot
def pair_plot(df):
    sns.pairplot(
        df[
            [
                'ApplicantIncome',
                'CoapplicantIncome',
                'LoanAmount',
                'Loan_Amount_Term'
            ]
        ]
    )
    plt.savefig("images/pair_plot.png")
    plt.show()