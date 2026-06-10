# app/app.py

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

# --------------------------------------------------
# Load trained model
# --------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_path = os.path.join(BASE_DIR, "saved_model", "stress_model.pkl")
model = joblib.load(model_path)

# --------------------------------------------------
# Streamlit App UI
# --------------------------------------------------
st.set_page_config(
    page_title="AI Stress Detection",
    page_icon="💆‍♀️",
    layout="centered"
)

st.title("💆‍♀️ AI Stress Detection App")
st.write("Adjust the sliders below to input your daily/weekly habits and predict your stress level.")

st.markdown("---")

# ------------------- Feature Sliders -------------------
st.header("Daily/Weekly Inputs")

sleep = st.slider("Sleep Hours per Day", 0, 12, 7)
work = st.slider("Work Hours per Day", 0, 12, 8)
screen = st.slider("Screen Time (hrs)", 0, 12, 5)
exercise = st.slider("Exercise Hours per Week", 0, 14, 3)
social = st.slider("Social Interaction Hours per Week", 0, 20, 5)
caffeine = st.slider("Caffeine Intake (cups per day)", 0, 10, 2)

st.markdown("---")

# ------------------- Prediction -------------------
if st.button("Predict Stress Level"):
    # Prepare input features
    features = np.array([[sleep, work, screen, exercise, social, caffeine]])
    
    # Make prediction
    prediction = model.predict(features)[0]
    probabilities = model.predict_proba(features)[0]

    st.subheader("✅ Predicted Stress Level")
    st.success(f"Stress Level: {prediction}")

    # Display probability chart
    st.subheader("📊 Prediction Probabilities")
    stress_classes = model.classes_
    prob_df = pd.DataFrame({
        "Stress Level": stress_classes,
        "Probability": probabilities
    })
    
    st.bar_chart(prob_df.set_index("Stress Level"))
    
st.markdown("---")
