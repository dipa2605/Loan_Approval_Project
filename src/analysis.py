import matplotlib.pyplot as plt
import seaborn as sns


def perform_analysis(df):

    # Explore Dataset
    print("Dataset Shape:")
    print(df.shape)

    print("\nDataset Information:")
    df.info()

    print("\nStatistical Summary:")
    print(df.describe())

    # Applicant Income Analysis

    print("\nApplicant Income Analysis:")
    print(df["ApplicantIncome"].describe())

    # Loan Amount Analysis
    print("\nLoan Amount Analysis:")
    print(df["LoanAmount"].describe())

    # Education-wise Approval
    print("\nEducation-wise Approval:")
    print(
        df.groupby(
            ["Education", "Loan_Status"]
        ).size()
    )

    # Credit History Analysis
    
    print("\nCredit History Analysis:")
    print(
        df.groupby(
            ["Credit_History", "Loan_Status"]
        ).size()
    )

    # Property Area Analysis
    print("\nProperty Area Analysis:")
    print(
        df["Property_Area"].value_counts()
    )


def create_visualizations(df):

    # Applicant Income Histogram
    plt.figure()
    sns.histplot(
        df["ApplicantIncome"],
        kde=True
    )
    plt.title("Applicant Income Distribution")
    plt.show()

    # Loan Amount Distribution
    plt.figure()
    sns.histplot(
        df["LoanAmount"],
        kde=True
    )
    plt.title("Loan Amount Distribution")
    plt.show()

    # Loan Status Count Plot
    plt.figure()
    sns.countplot(
        x="Loan_Status",
        data=df
    )
    plt.title("Loan Status")
    plt.show()

    # Education Bar Chart
    plt.figure()
    sns.countplot(
        x="Education",
        hue="Loan_Status",
        data=df
    )
    plt.title("Education-wise Approval")
    plt.show()

    # Property Area Pie Chart
    plt.figure()
    df["Property_Area"].value_counts().plot(
        kind="pie",
        autopct="%1.1f%%"
    )
    plt.title("Property Area Distribution")
    plt.ylabel("")
    plt.show()

    # Credit History Analysis
    plt.figure()
    sns.countplot(
        x="Credit_History",
        hue="Loan_Status",
        data=df
    )
    plt.title("Credit History Analysis")
    plt.show()

    # Loan Amount Box Plot
    plt.figure()
    sns.boxplot(
        x="Loan_Status",
        y="LoanAmount",
        data=df
    )
    plt.title("Loan Amount Box Plot")
    plt.show()

    # Income vs Loan Amount
    plt.figure()
    sns.scatterplot(
        x="ApplicantIncome",
        y="LoanAmount",
        hue="Loan_Status",
        data=df
    )
    plt.title("Income vs Loan Amount")
    plt.show()

    # Correlation Heatmap
    plt.figure(figsize=(10, 6))

    numeric_data = df.select_dtypes(
        include="number"
    )

    sns.heatmap(
        numeric_data.corr(),
        annot=True
    )

    plt.title("Correlation Heatmap")
    plt.show()

    # Pair Plot
    sns.pairplot(
        df[
            [
                "ApplicantIncome",
                "CoapplicantIncome",
                "LoanAmount",
                "Loan_Amount_Term"
            ]
        ]
    )

plt.show()