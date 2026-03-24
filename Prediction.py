import joblib
import pandas as pd


# Load the trained model
model = joblib.load('soil_fertility_model.pkl')

def predict_soil_fertility(pH, Nitrogen, Phosphorus, Potassium, Organic_Matter, Temperature, Moisture):
    # Prepare the input data as a DataFrame
    input_data = pd.DataFrame({
        'pH': [pH],
        'Nitrogen': [Nitrogen],
        'Phosphorus': [Phosphorus],
        'Potassium': [Potassium],
        'Organic_Matter': [Organic_Matter],
        'Temperature': [Temperature],
        'Moisture': [Moisture]
    })
    
    # Predict the fertility index
    fertility_index = model.predict(input_data)[0]
    
    return fertility_index

# Example of using the function:
fertility_prediction = predict_soil_fertility(pH=6.5, Nitrogen=0.35, Phosphorus=0.25, Potassium=0.4, Organic_Matter=3.0, Temperature=22.5, Moisture=30.0)
print(f"Predicted Soil Fertility Index: {fertility_prediction:.2f}")
