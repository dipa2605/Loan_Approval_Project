-- Count total loan applications.  
SELECT COUNT(*) AS total_applications FROM loan_data;

--  Find approved and rejected loans.  
SELECT Loan_Status,COUNT(*) AS Total_Loans FROM loan_data GROUP BY Loan_Status;

-- Approved Loans
SELECT COUNT(*) AS Approved_Loans FROM loan_data WHERE Loan_Status='Y';

-- Rejected Loans
SELECT COUNT(*) AS Rejected_Loans FROM loan_data WHERE Loan_Status='N';

--  Calculate average loan amount.  
SELECT ROUND(AVG(LoanAmount),2) AS Average_Loan_Amount FROM loan_data;

--  Find average applicant income.  
SELECT ROUND(AVG(ApplicantIncome),2) AS Average_Applicant_Income FROM loan_data;

--  Analyze loan approval by education level. 
SELECT Education,Loan_Status,COUNT(*) AS Total_Applications FROM loan_data GROUP BY Education,Loan_Status
ORDER BY Education,Loan_Status;

-- Education-wise approval rate
SELECT
    Education,
    COUNT(*) AS Total_Applications,
    SUM(
        CASE
            WHEN Loan_Status = 'Y'
            THEN 1
            ELSE 0
        END
    ) AS Approved_Loans,
    SUM(
        CASE
            WHEN Loan_Status = 'N'
            THEN 1
            ELSE 0
        END
    ) AS Rejected_Loans,
    ROUND(
        SUM(
            CASE
                WHEN Loan_Status = 'Y'
                THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*),
        2
    ) AS Approval_Rate
FROM loan_data
GROUP BY Education;

--  Find approval rate by gender.  
SELECT
    Gender,
    COUNT(*) AS Total_Applications,
    SUM(
        CASE
            WHEN Loan_Status = 'Y'
            THEN 1
            ELSE 0
        END
    ) AS Approved_Loans,
    SUM(
        CASE
            WHEN Loan_Status = 'N'
            THEN 1
            ELSE 0
        END
    ) AS Rejected_Loans,
    ROUND(
        SUM(
            CASE
                WHEN Loan_Status = 'Y'
                THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*),
        2
    ) AS Approval_Rate_Percentage
FROM loan_data
GROUP BY Gender;

--  Rank applicants based on loan amount. 
SELECT Loan_ID,
       ApplicantIncome,
       LoanAmount,
       Loan_Status,
       RANK() OVER(
        ORDER BY LoanAmount DESC
       ) AS Loan_Amount_Rank
FROM loan_data;

--  Calculate average loan term.  
SELECT ROUND(AVG(Loan_amount_Term),
2) AS Average_Loan_Term FROM loan_data;

--  Identify customers with the highest income. 
SELECT Loan_ID,Gender,Education,ApplicantIncome,CoapplicantIncome,LoanAmount,Loan_Status
FROM loan_data WHERE ApplicantIncome=(SELECT MAX(ApplicantIncome) FROM loan_data);

--  Analyze property area distribution. 
SELECT
    Property_Area,
    COUNT(*) AS Total_Applications
FROM loan_data
GROUP BY Property_Area
ORDER BY Total_Applications DESC;


-- Property Area-wise Approval Analysis
SELECT
    Property_Area,
    COUNT(*) AS Total_Applications,
    SUM(
        CASE
            WHEN Loan_Status = 'Y'
            THEN 1
            ELSE 0
        END
    ) AS Approved_Loans,
    SUM(
        CASE
            WHEN Loan_Status = 'N'
            THEN 1
            ELSE 0
        END
    ) AS Rejected_Loans,
    ROUND(
        SUM(
            CASE
                WHEN Loan_Status = 'Y'
                THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*),
        2
    ) AS Approval_Rate
FROM loan_data
GROUP BY Property_Area;