import streamlit as st


cp_options = {
    "Typical Angina": 0,
    "Atypical Angina": 1,
    "Non-anginal Pain": 2,
    "Asymptomatic": 3
}
cp = st.selectbox("Chest Pain Type", list(cp_options.keys()))
cp_value = cp_options[cp]

trestbps = st.number_input("Resting Blood Pressure (mm Hg)", 80, 200, 120)


chol = st.number_input("Serum Cholesterol (mg/dl)", 100, 600, 200)


fbs_options = {"≤ 120 mg/dl": 0, "> 120 mg/dl": 1}
fbs = st.selectbox("Fasting Blood Sugar", list(fbs_options.keys()))
fbs_value = fbs_options[fbs]

 = {
    "Normal": 0,
    "ST-T Wave Abnormality": 1,
    "Left Ventricular Hypertrophy": 2
}
restecg = st.selectbox("Resting ECG", list(restecg_options.keys()))
restecg_value = restecg_options[restecg]


thalach = st.number_input("Maximum Heart Rate Achieved", 60, 220, 150)


exang_options = {"No": 0, "Yes": 1}
exang = st.selectbox("Exercise Induced Angina", list(exang_options.keys()))
exang_value = exang_options[exang]

oldpeak = st.number_input("ST Depression (Oldpeak)", 0.0, 10.0, 1.0)


slope_options = {
    "Upsloping": 0,
    "Flat": 1,
    "Downsloping": 2
}
slope = st.selectbox("Slope of Peak Exercise ST Segment", list(slope_options.keys()))
slope_value = slope_options[slope]
