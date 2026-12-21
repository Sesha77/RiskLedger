# RiskLedger
# CreditPulse – AI-Powered Credit Risk Assessment & Portfolio Monitoring System

An end-to-end credit risk assessment and portfolio monitoring project integrating Machine Learning, Python, MySQL, Streamlit and Power BI to support data-driven credit risk evaluation.

## 1. Project Overview

**CreditPulse** is a machine learning-based credit risk assessment system designed to evaluate credit applicants, predict potential credit risk and monitor loan portfolio information through interactive dashboards.

The project combines financial data analysis and machine learning techniques to classify applicants into Good Credit and Bad Credit categories. It also integrates a MySQL database for storing applicant and risk assessment records and Power BI for portfolio-level reporting and visualization.

The system demonstrates how data analytics and predictive modelling can support credit risk analysis and financial decision-making.

## 2. Project Objectives

- Analyse applicant financial and demographic information to understand credit risk patterns.
- Develop machine learning models to classify applicants based on credit risk.
- Compare model performance using appropriate classification evaluation metrics.
- Identify potentially high-risk applicants through predictive analysis.
- Store applicant, loan and risk assessment information in a MySQL database.
- Build an interactive Streamlit application for credit risk predictions.
- Develop Power BI dashboards to monitor credit portfolio performance and risk distribution.
- Demonstrate the practical application of financial analytics and machine learning in credit risk management.

## 3. Key Features

### A. Credit Data Analysis
- Exploratory Data Analysis (EDA).
- Data cleaning and preprocessing.
- Analysis of credit-related variables.
- Identification of patterns and relationships in credit data.

### B. Machine Learning-Based Risk Prediction
Three classification algorithms were implemented and evaluated:

- Logistic Regression
- Decision Tree
- Random Forest

The models were compared using:
- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC

Logistic Regression was selected as the primary prediction model based on the evaluation results.

### C. Credit Risk Prediction Application
The Streamlit application provides an interactive interface to:
- Enter applicant information.
- Generate credit risk predictions.
- View predicted credit risk categories.
- Review prediction probabilities.
- Connect to the MySQL database for record storage.

### D. MySQL Database Integration

MySQL is used to maintain the project's structured data.

Database: `creditpulse_db`

Tables:
- `applicants`
- `loans`
- `risk_assessment`

The database stores applicant details, loan information and corresponding risk assessment results.

### E. Power BI Portfolio Dashboard

Two dashboard pages were developed:

**Page 1 – Credit Portfolio Overview & Risk Monitoring**
- Total applicants
- Total loans
- High-risk applicants
- Low-risk applicants
- Average loan amount
- Portfolio overview indicators

**Page 2 – Credit Risk Analysis**
- Credit risk distribution
- Risk-related portfolio analysis
- Visual analysis of applicant and loan characteristics

## 4. Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Model Explainability | SHAP |
| Web Application | Streamlit |
| Database | MySQL |
| Database Connectivity | MySQL Connector |
| Business Intelligence | Microsoft Power BI |
| Development Environment | Visual Studio Code, Jupyter Notebook |
| Version Control | Git and GitHub |

## 5. Project Architecture

The project follows an integrated workflow connecting data analysis, machine learning, application development, database storage and business intelligence reporting.

```mermaid
flowchart TD
    A[German Credit Dataset] --> B[Data Cleaning and Preprocessing]
    B --> C[Exploratory Data Analysis]
    C --> D[Feature Preparation]
    D --> E[Machine Learning Models]
    E --> F[Model Evaluation and Comparison]
    F --> G[Selected Logistic Regression Model]
    G --> H[Streamlit Prediction Application]
    H --> I[Credit Risk Prediction]
    I --> J[MySQL Database]
    J --> K[Power BI Dashboard]
    K --> L[Credit Portfolio Monitoring]
```

### Workflow Explanation

1. **Data Input:** The German Credit dataset is used as the primary data source.
2. **Data Preprocessing:** Data is cleaned, transformed and prepared for model development.
3. **Exploratory Analysis:** Credit-related variables and patterns are analysed.
4. **Model Development:** Logistic Regression, Decision Tree and Random Forest models are trained and evaluated.
5. **Model Selection:** Logistic Regression is selected as the primary model based on the evaluation results.
6. **Prediction Interface:** The trained model is integrated into a Streamlit application.
7. **Database Storage:** Applicant, loan and risk assessment information is stored in MySQL.
8. **Business Intelligence:** Power BI dashboards provide portfolio-level monitoring and risk analysis.

## 6. Dataset Information

**Dataset:** German Credit Dataset (Statlog)

The dataset contains 1,000 credit applicant records and financial, demographic and credit-related attributes.

**Target Classification:**

| Original Risk Value | Project Classification |
|---|---|
| 1 | Good Credit (0) |
| 2 | Bad Credit (1) |

**Class Distribution:**
- Good Credit: 700 records
- Bad Credit: 300 records

The dataset was used for exploratory analysis, preprocessing, model training and performance evaluation.

## 7. Model Performance & Evaluation

Three machine learning classification algorithms were evaluated on the test dataset.

### Model Comparison

| Evaluation Metric | Logistic Regression | Decision Tree | Random Forest |
|---|---:|---:|---:|
| Accuracy | 0.750 | 0.570 | 0.725 |
| Precision | 0.558 | 0.377 | 0.531 |
| Recall | 0.800 | 0.667 | 0.717 |
| F1-score | 0.658 | 0.482 | 0.610 |
| ROC-AUC | 0.806 | 0.599 | 0.797 |

### Model Selection

**Selected Model: Logistic Regression**

Logistic Regression achieved the highest ROC-AUC (0.806), recall (0.800) and F1-score (0.658) among the three evaluated models.

It was selected as the primary model for the prediction application.

### Confusion Matrix – Logistic Regression

| Actual / Predicted | Good Credit | Bad Credit |
|---|---:|---:|
| Good Credit | 102 | 38 |
| Bad Credit | 12 | 48 |

The model correctly classified 102 Good Credit applicants and 48 Bad Credit applicants in the test set.

Its recall of 80% for the Bad Credit class indicates that it identified 48 out of 60 actual Bad Credit cases.

## 8. Model Explainability

Random Forest was also explored with SHAP (SHapley Additive exPlanations) to examine feature contributions to model predictions.

This provides an explainability component to the project by helping analyse how input features influence model outputs.

## 9. Project Results

The completed project demonstrates an integrated credit risk analytics workflow.

- Developed and evaluated three machine learning classification models.
- Selected Logistic Regression as the primary prediction model.
- Implemented an interactive Streamlit-based credit risk prediction interface.
- Integrated MySQL for applicant, loan and risk assessment data storage.
- Developed two Power BI dashboard pages for portfolio monitoring and risk analysis.
- Validated database records and probability outputs during testing.

**Database validation results:**
- 1,004 applicant records.
- 1,004 loan records.
- 1,004 risk assessment records.
- No missing linked records in the validated applicant-loan-risk assessment joins.
- No invalid prediction probabilities in the validation performed.

## 10. Business Applications

The project demonstrates concepts relevant to:

- Credit Risk Analysis
- Credit Underwriting Support
- Loan Portfolio Monitoring
- Financial Data Analysis
- Risk Classification
- Predictive Analytics
- Business Intelligence Reporting

The system is an academic and portfolio project. Its predictions should be treated as analytical support rather than as a substitute for a bank's formal credit underwriting process.

## 11. Project Structure

```text
CreditPulse/
│
├── models/
│   ├── decision_tree.pkl
│   ├── logistic_regression.pkl
│   └── random_forest.pkl
│
├── screenshots/
│
├── 01_credit_data_analysis.ipynb
├── app.py
├── creditpulse_db_test.py
├── creditpulse_model_comparison.csv
├── creditpulse_mysql.py
├── CreditPulse_Dashboard.pbix
├── README.md
└── .gitignore
```

## 12. Future Enhancements

- Integrate additional credit risk datasets.
- Explore advanced classification algorithms and hyperparameter tuning.
- Improve model explainability with detailed SHAP visualizations.
- Introduce model monitoring and performance tracking.
- Enhance the Streamlit interface with additional applicant and portfolio insights.
- Implement automated credit risk reporting.

## 13. Author

**Seshathri Balan G**

MBA – Finance & Business Analytics

BE – Computer Science and Engineering (AI & ML)

**GitHub:** [Sesha77](https://github.com/Sesha77)

**Project Repository:** [RiskLedger – CreditPulse](https://github.com/Sesha77/RiskLedger)

---

*CreditPulse – Applying Machine Learning and Financial Analytics to Credit Risk Assessment and Portfolio Monitoring.*
