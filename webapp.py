import streamlit as st
import pandas as pd
import joblib

# Load the model
model = joblib.load('soil_fertility_model.pkl')

def predict_soil_fertility(pH, Nitrogen, Phosphorus, Potassium, Organic_Matter, Temperature, Moisture):
    input_data = pd.DataFrame({
        'pH': [pH],
        'Nitrogen': [Nitrogen],
        'Phosphorus': [Phosphorus],
        'Potassium': [Potassium],
        'Organic_Matter': [Organic_Matter],
        'Temperature': [Temperature],   
        'Moisture': [Moisture]
    })
    
    fertility_index = model.predict(input_data)[0]
    return fertility_index

# Streamlit app UI
st.title("Soil Fertility Prediction")

pH = st.slider("pH", 5.0, 8.0, 6.5)
Nitrogen = st.slider("Nitrogen (%)", 0.1, 0.5, 0.35)
Phosphorus = st.slider("Phosphorus (%)", 0.1, 0.4, 0.25)
Potassium = st.slider("Potassium (%)", 0.2, 0.6, 0.4)
Organic_Matter = st.slider("Organic Matter (%)", 1.5, 5.0, 3.0)
Temperature = st.slider("Temperature (°C)", 15.0, 30.0, 22.5)
Moisture = st.slider("Moisture (%)", 15.0, 40.0, 30.0)

if st.button("Predict Soil Fertility"):
    fertility_prediction = predict_soil_fertility(pH, Nitrogen, Phosphorus, Potassium, Organic_Matter, Temperature, Moisture)
    st.write(f"Predicted Soil Fertility Index: {fertility_prediction:.2f}")