
import os
from src.load_data import load_data
from src.preprocessing import *
from src.analysis import *
from src.visualization import *
from src.reports import generate_report

# Create Required Folders

os.makedirs("images", exist_ok=True)
os.makedirs("reports", exist_ok=True)

#load the dataset
print("\n" + "=" *60)
print("Loading Dataset")
print("=" *60)

df= load_data("data/loan_prediction.csv")


# Data Preprocessing

print("\n" + "=" * 60)
print("DATA PREPROCESSING")
print("=" * 60)

dataset_info(df)

check_missing_value(df)

applicant_income(df)

loan_amount_distribution(df)

generate_business_insights(df)

df= remove_duplicates(df)

# Save Clean Dataset
save_clean_data(df)

# Exploratory Data Analysis

print("\n" + "=" * 60)
print("DATA ANALYSIS")
print("=" * 60)

perform_analysis(df)

# Data Visualization

print("\n" + "=" * 60)
print("GENERATING VISUALIZATIONS")

applicant_income_histogram(df)

loan_amount_distribution(df)

loan_status_count(df)

education_bar_chart(df)

property_area_pie(df)

credit_history_analysis(df)

loan_amount_boxplot(df)

income_loan_scatter(df)

correlation_heatmap(df)

pair_plot(df)

# Generate Reports

print("\n" + "=" * 60)
print("GENERATING REPORT")
print("=" * 60)
generate_report(df)

# Project Completion

print("\n" + "=" * 60)
print("Project completed succesfully")
print("=" * 60)