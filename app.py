import streamlit as st
import joblib
import json
import pandas as pd

st.set_page_config(
    page_title="5G Security Dashboard",
    page_icon="🛡️",
    layout="wide"
)

# Load AI model
model = joblib.load("5G_intrusion_Model.pkl")

# Load feature names
with open("feature_names.json", "r") as file:
    feature_names = json.load(file)

st.title("5G Network Security Dashboard")
st.subheader("AI-Based Intrusion Detection System")

st.write("Enter network traffic values below.")

input_values = []

for feature in feature_names:
    value = st.number_input(
        feature,
        value=0.0
    )
    input_values.append(value)

if st.button("Detect Threat"):
    input_data = pd.DataFrame(
        [input_values],
        columns=feature_names
    )

    prediction = model.predict(input_data)[0]

    if prediction == "Normal":
        st.success("Normal Traffic Detected")
    else:
        st.error("Attack Detected!")

st.divider()
st.caption("5G AI-Based Intrusion Detection Project")