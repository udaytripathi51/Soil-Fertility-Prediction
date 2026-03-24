from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
import pandas as pd

# Load the synthetic data
data = pd.read_csv('synthetic_soil_data.csv')

# Split data into features and target variable
X = data.drop(columns=['Fertility_Index'])  # Features
y = data['Fertility_Index']  # Target variable

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the Random Forest model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Predict on the test set
y_pred = model.predict(X_test)
    
# Calculate the Mean Squared Error
mse = mean_squared_error(y_test, y_pred)
print(f"Mean Squared Error: {mse:.4f}")

# Save the model for later use
import joblib
joblib.dump(model, 'soil_fertility_model.pkl')
