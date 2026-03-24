import numpy as np
import pandas as pd

# Random seed for reproducibility
np.random.seed(42)

# Number of data points
n_samples = 1000

# Features for the dataset (randomly generated for illustration)
pH = np.random.uniform(5.0, 8.0, n_samples)  # Soil pH between 5 and 8
Nitrogen = np.random.uniform(0.1, 0.5, n_samples)  # Nitrogen percentage
Phosphorus = np.random.uniform(0.1, 0.4, n_samples)  # Phosphorus percentage
Potassium = np.random.uniform(0.2, 0.6, n_samples)  # Potassium percentage
Organic_Matter = np.random.uniform(1.5, 5.0, n_samples)  # Organic matter percentage
Temperature = np.random.uniform(15.0, 30.0, n_samples)  # Temperature in °C
Moisture = np.random.uniform(15.0, 40.0, n_samples)  # Moisture in percentage

# Soil Fertility Index (target) based on a weighted sum of the features, with noise added
fertility_index = (pH * 0.2 + Nitrogen * 0.4 + Phosphorus * 0.3 + Potassium * 0.1 +
                   Organic_Matter * 0.25 + Temperature * 0.15 + Moisture * 0.05 +
                   np.random.normal(0, 0.1, n_samples))  # Add some noise

# Create a DataFrame
data = pd.DataFrame({
    'pH': pH,
    'Nitrogen': Nitrogen,
    'Phosphorus': Phosphorus,
    'Potassium': Potassium,
    'Organic_Matter': Organic_Matter,
    'Temperature': Temperature,
    'Moisture': Moisture,
    'Fertility_Index': fertility_index  # Target variable
})

# Save to CSV for use later
data.to_csv('synthetic_soil_data.csv', index=False)

# Display sample data
print(data.head())
