
import streamlit as st
import pandas as pd
import joblib
import mysql.connector


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="CreditPulse",
    page_icon="💳",
    layout="wide"
)


# ==========================================
# 2. LOAD MACHINE LEARNING MODEL
# ==========================================

@st.cache_resource
def load_model():
    return joblib.load("models/logistic_regression.pkl")


model = load_model()


# ==========================================
# 3. MYSQL DATABASE CONNECTION
# ==========================================

def get_db_connection(password):

    return mysql.connector.connect(
        host="localhost",
        port=3306,
        user="creditpulse_user",
        password=password,
        database="creditpulse_db"
    )


# ==========================================
# 4. SAVE ASSESSMENT TO MYSQL
# ==========================================

def save_assessment(
    applicant,
    bad_probability,
    risk_category,
    password
):

    connection = None
    cursor = None

    try:

        connection = get_db_connection(password)
        cursor = connection.cursor()

        # Extract one applicant record from DataFrame
        row = applicant.iloc[0]

        # ----------------------------------
        # SAVE APPLICANT INFORMATION
        # ----------------------------------

        applicant_query = """
        INSERT INTO applicants
        (age, employment, savings, credit_history)
        VALUES (%s, %s, %s, %s)
        """

        applicant_values = (
            int(row["age"]),
            str(row["employment"]),
            str(row["savings"]),
            str(row["credit_history"])
        )

        cursor.execute(
            applicant_query,
            applicant_values
        )

        applicant_id = cursor.lastrowid

        # ----------------------------------
        # SAVE LOAN INFORMATION
        # ----------------------------------

        loan_query = """
        INSERT INTO loans
        (applicant_id, loan_amount, loan_duration, purpose)
        VALUES (%s, %s, %s, %s)
        """

        loan_values = (
            applicant_id,
            float(row["credit_amount"]),
            int(row["duration"]),
            str(row["purpose"])
        )

        cursor.execute(
            loan_query,
            loan_values
        )

        # ----------------------------------
        # SAVE RISK ASSESSMENT
        # ----------------------------------

        risk_query = """
        INSERT INTO risk_assessment
        (applicant_id, default_probability, risk_category)
        VALUES (%s, %s, %s)
        """

        risk_values = (
            applicant_id,
            float(bad_probability / 100),
            str(risk_category)
        )

        cursor.execute(
            risk_query,
            risk_values
        )

        # Commit all three records together
        connection.commit()

        return applicant_id

    except mysql.connector.Error:

        if connection is not None:
            connection.rollback()

        raise

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None and connection.is_connected():
            connection.close()


# ==========================================
# 5. APPLICATION HEADING
# ==========================================

st.title("💳 CreditPulse")

st.subheader(
    "AI-Powered Credit Risk Assessment System"
)

st.write(
    "Credit Risk Assessment and Prediction Platform"
)

st.divider()


# ==========================================
# 6. DATABASE PASSWORD INPUT
# ==========================================

with st.sidebar:

    st.header("Database Connection")

    db_password = st.text_input(
        "MySQL Database Password",
        type="password"
    )

    st.caption(
        "Password is used for this application session."
    )


# ==========================================
# 7. APPLICANT INFORMATION FORM
# ==========================================

st.header("Applicant Information")

with st.form("credit_application"):

    # --------------------------------------
    # LOAN INFORMATION
    # --------------------------------------

    st.subheader("1. Loan Information")

    col1, col2 = st.columns(2)

    with col1:

        duration = st.number_input(
            "Loan Duration (months)",
            4, 72, 12
        )

        credit_amount = st.number_input(
            "Credit Amount",
            250, 18424, 3000
        )

        purpose = st.selectbox(
            "Loan Purpose",
            [
                "A40", "A41", "A410", "A42", "A43",
                "A44", "A45", "A46", "A48", "A49"
            ]
        )

        installment_rate = st.selectbox(
            "Installment Rate",
            [1, 2, 3, 4]
        )

    with col2:

        checking_account = st.selectbox(
            "Checking Account",
            ["A11", "A12", "A13", "A14"]
        )

        credit_history = st.selectbox(
            "Credit History",
            ["A30", "A31", "A32", "A33", "A34"]
        )

        savings = st.selectbox(
            "Savings",
            ["A61", "A62", "A63", "A64", "A65"]
        )

        employment = st.selectbox(
            "Employment",
            ["A71", "A72", "A73", "A74", "A75"]
        )

    # --------------------------------------
    # PERSONAL INFORMATION
    # --------------------------------------

    st.subheader("2. Personal Information")

    col3, col4 = st.columns(2)

    with col3:

        age = st.number_input(
            "Age",
            19, 75, 30
        )

        personal_status_sex = st.selectbox(
            "Personal Status and Sex",
            ["A91", "A92", "A93", "A94"]
        )

        residence_since = st.selectbox(
            "Years at Current Residence",
            [1, 2, 3, 4]
        )

        dependents = st.selectbox(
            "Number of Dependents",
            [1, 2]
        )

        foreign_worker = st.selectbox(
            "Foreign Worker",
            ["A201", "A202"]
        )

    with col4:

        property = st.selectbox(
            "Property",
            ["A121", "A122", "A123", "A124"]
        )

        housing = st.selectbox(
            "Housing",
            ["A151", "A152", "A153"]
        )

        job = st.selectbox(
            "Job",
            ["A171", "A172", "A173", "A174"]
        )

        telephone = st.selectbox(
            "Telephone",
            ["A191", "A192"]
        )

    # --------------------------------------
    # FINANCIAL BACKGROUND
    # --------------------------------------

    st.subheader("3. Financial Background")

    col5, col6 = st.columns(2)

    with col5:

        other_debtors = st.selectbox(
            "Other Debtors",
            ["A101", "A102", "A103"]
        )

        other_installment_plans = st.selectbox(
            "Other Installment Plans",
            ["A141", "A142", "A143"]
        )

    with col6:

        existing_credits = st.selectbox(
            "Existing Credits",
            [1, 2, 3, 4]
        )

    submit = st.form_submit_button(
        "Assess Credit Risk",
        use_container_width=True
    )


# ==========================================
# 8. MACHINE LEARNING PREDICTION
# ==========================================

if submit:

    applicant = pd.DataFrame([{

        "checking_account": checking_account,
        "duration": duration,
        "credit_history": credit_history,
        "purpose": purpose,
        "credit_amount": credit_amount,
        "savings": savings,
        "employment": employment,
        "installment_rate": installment_rate,
        "personal_status_sex": personal_status_sex,
        "other_debtors": other_debtors,
        "residence_since": residence_since,
        "property": property,
        "age": age,
        "other_installment_plans": other_installment_plans,
        "housing": housing,
        "existing_credits": existing_credits,
        "job": job,
        "dependents": dependents,
        "telephone": telephone,
        "foreign_worker": foreign_worker

    }])

    prediction = model.predict(applicant)[0]

    probabilities = model.predict_proba(applicant)[0]

    probability_map = dict(
        zip(model.classes_, probabilities)
    )

    good_probability = probability_map[0] * 100
    bad_probability = probability_map[1] * 100

    risk_category = (
        "High Risk" if prediction == 1
        else "Low Risk"
    )

    # --------------------------------------
    # DISPLAY PREDICTION
    # --------------------------------------

    st.divider()

    st.header("Credit Risk Assessment Results")

    if prediction == 0:

        st.success(
            "Predicted Category: Good Credit"
        )

    else:

        st.error(
            "Predicted Category: Bad Credit"
        )

    col7, col8 = st.columns(2)

    col7.metric(
        "Good Credit Probability",
        f"{good_probability:.2f}%"
    )

    col8.metric(
        "Bad Credit Probability",
        f"{bad_probability:.2f}%"
    )

    st.caption(
        "Model prediction is an analytical assessment, "
        "not an automatic lending approval."
    )

    # --------------------------------------
    # SAVE TO MYSQL
    # --------------------------------------

    st.subheader("Database Storage")

    if not db_password:

        st.warning(
            "Enter your MySQL password in the sidebar "
            "to save this assessment."
        )

    else:

        try:

            applicant_id = save_assessment(
                applicant,
                bad_probability,
                risk_category,
                db_password
            )

            st.success(
                f"Assessment saved successfully! "
                f"Applicant ID: {applicant_id}"
            )

        except mysql.connector.Error as error:

            st.error(
                f"Could not save assessment to MySQL: {error}"
            )


# ==========================================
# 9. FOOTER
# ==========================================

st.divider()

st.caption(
    "CreditPulse | AI-Powered Credit Risk Analytics"
)
