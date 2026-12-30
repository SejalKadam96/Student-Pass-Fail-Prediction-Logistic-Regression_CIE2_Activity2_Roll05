
import streamlit as st
import pandas as pd
import joblib

# Page settings
st.set_page_config(
    page_title="Student Pass/Fail Prediction",
    page_icon="🎓",
    layout="wide"
)

# Load trained model
@st.cache_resource
def load_model():
    return joblib.load("model.pkl")

model = load_model()

# App title
st.title("🎓 Student Pass/Fail Prediction")
st.write(
    "Enter student details below to predict "
    "the student's performance."
)

st.subheader("Enter Student Details")

# Numeric inputs
col1, col2 = st.columns(2)

with col1:
    Hours_Studied = st.number_input("Hours Studied", min_value=0.0, value=5.0)
    Attendance = st.number_input("Attendance (%)", min_value=0.0, max_value=100.0, value=80.0)
    Sleep_Hours = st.number_input("Sleep Hours", min_value=0.0, value=7.0)
    Previous_Scores = st.number_input("Previous Scores", min_value=0.0, value=70.0)
    Tutoring_Sessions = st.number_input("Tutoring Sessions", min_value=0, value=1)
    Physical_Activity = st.number_input("Physical Activity", min_value=0, value=3)

with col2:
    Parental_Involvement = st.selectbox("Parental Involvement", ["High", "Medium", "Low"])
    Access_to_Resources = st.selectbox("Access to Resources", ["High", "Medium", "Low"])
    Extracurricular_Activities = st.selectbox("Extracurricular Activities", ["Yes", "No"])
    Motivation_Level = st.selectbox("Motivation Level", ["High", "Medium", "Low"])
    Internet_Access = st.selectbox("Internet Access", ["Yes", "No"])
    Family_Income = st.selectbox("Family Income", ["High", "Medium", "Low"])
    Teacher_Quality = st.selectbox("Teacher Quality", ["High", "Medium", "Low"])
    School_Type = st.selectbox("School Type", ["Private", "Public"])
    Peer_Influence = st.selectbox("Peer Influence", ["Positive", "Neutral", "Negative"])
    Learning_Disabilities = st.selectbox("Learning Disabilities", ["No", "Yes"])
    Parental_Education_Level = st.selectbox(
        "Parental Education Level",
        ["College", "High School", "Postgraduate"]
    )
    Distance_from_Home = st.selectbox(
        "Distance from Home",
        ["Near", "Moderate", "Far"]
    )
    Gender = st.selectbox("Gender", ["Female", "Male"])

# Prediction button
if st.button("Predict Student Performance"):

    input_data = pd.DataFrame([{
        "Hours_Studied": Hours_Studied,
        "Attendance": Attendance,
        "Parental_Involvement": Parental_Involvement,
        "Access_to_Resources": Access_to_Resources,
        "Extracurricular_Activities": Extracurricular_Activities,
        "Sleep_Hours": Sleep_Hours,
        "Previous_Scores": Previous_Scores,
        "Motivation_Level": Motivation_Level,
        "Internet_Access": Internet_Access,
        "Tutoring_Sessions": Tutoring_Sessions,
        "Family_Income": Family_Income,
        "Teacher_Quality": Teacher_Quality,
        "School_Type": School_Type,
        "Peer_Influence": Peer_Influence,
        "Physical_Activity": Physical_Activity,
        "Learning_Disabilities": Learning_Disabilities,
        "Parental_Education_Level": Parental_Education_Level,
        "Distance_from_Home": Distance_from_Home,
        "Gender": Gender
    }])

    prediction = model.predict(input_data)[0]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.success("Prediction: Pass / Higher Performance")
    else:
        st.warning("Prediction: Fail / Lower Performance")

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(input_data)[0]
        st.write(f"Prediction probability: {max(probabilities) * 100:.2f}%")

st.caption("Academic project using Logistic Regression.")
