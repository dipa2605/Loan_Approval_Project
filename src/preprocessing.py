import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset.
df = pd.read_csv("data/loan_prediction.csv")
def dataset_info(df):
    # Explore dataset.
    print("\n============Data Set ===========")
    print(df.head())  

    print("\n============Rows and Columns ===========")
    print(df.shape)

    print("\n=============Dataset info ============")
    print(df.info())

    print("\n===========Statistical Summary ============")
    print(df.describe())

    print("\n===========Column Names ============")
    print(df.columns)
#  Handle missing values.
def check_missing_value(df):
    print("\n========================Check missing values==============")
    print(df.isnull().sum())

# Remove duplicate records.

def remove_duplicates(df):
    df=df.drop_duplicates()
    return df

#  Analyze applicant income.
def applicant_income(df):
    print(df['ApplicantIncome'].describe())

#  Analyze loan amount distribution.
def loan_amount_distribution(df):
    print(df['LoanAmount'].describe())

#  Analyze education-wise approvals.
def education_wise_approvals(df):
    print("Education-wise Loan Approvals:")
    print(df.groupby(['Education', 'Loan_Status']).size())

#  Analyze credit history.
def analyze_credit_history(df):
    print("Credit History Analysis:")
    print(df['Credit_History'].value_counts())

#  Analyze property area.
def analyze_property_area(df):
    print("Property Area Analysis:")
    print(df['Property_Area'].value_counts())

#  Generate business insights.

def generate_business_insights(df):
    print("Total Applications:", len(df))
    print("Approved Loans:", (df['Loan_Status'] == 'Y').sum())
    print("Rejected Loans:", (df['Loan_Status'] == 'N').sum())
    print("Average Income:", df['ApplicantIncome'].mean())
    print("Average Loan Amount:", df['LoanAmount'].mean())

def save_clean_data(df):
    df.to_csv("data/loan_cleaned.csv", index=False)
    print("\nCleaned dataset saved successfully")





