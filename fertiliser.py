def recommend_fertilizer():
    """
    Takes user input for soil parameters and recommends fertilizer type and amount specifically for paddy crops based on scientific guidelines.
    
    Returns:
        dict: Recommended fertilizer type and required amount (kg/ha).
    """
    
    # Get user input
    soil_data = {
        "pH": float(input("Enter soil pH: ")),
        "Nitrogen": float(input("Enter Nitrogen content (kg/ha): ")),
        "Phosphorus": float(input("Enter Phosphorus content (kg/ha): ")),
        "Potassium": float(input("Enter Potassium content (kg/ha): ")),
        "Organic_Matter": float(input("Enter Organic Matter content (%): ")),
        "Temperature": float(input("Enter Soil Temperature (°C): ")),
        "Moisture": float(input("Enter Soil Moisture (%): ")),
        "Fertility_Index": float(input("Enter Fertility Index: "))
    }
    
    recommendations = []
    fertilizer_amount = {}
    
    # Check pH levels
    if soil_data['pH'] < 5.5:
        recommendations.append("Apply Agricultural Lime (CaCO3) to increase pH. Best applied before planting.")
    elif soil_data['pH'] > 7.5:
        recommendations.append("Apply Elemental Sulfur (S) to decrease pH. Incorporate into the soil evenly.")
    
    # Nutrient-based fertilizer recommendations for paddy
    if soil_data['Nitrogen'] < 0.3:
        recommendations.append("Apply Urea (46-0-0) or Ammonium Sulfate (21-0-0) for Nitrogen supplementation. Best applied in split doses at tillering and panicle initiation stages.")
        fertilizer_amount['Nitrogen'] = round((0.3 - soil_data['Nitrogen']) * 650, 2)  # Adjusted for paddy crops
    elif soil_data['Nitrogen'] < 0.5:
        recommendations.append("Moderate Nitrogen deficiency detected. Consider adding Azolla or Green Manure.")
        fertilizer_amount['Nitrogen'] = round((0.5 - soil_data['Nitrogen']) * 450, 2)
    
    if soil_data['Phosphorus'] < 0.2:
        recommendations.append("Apply Single Superphosphate (SSP 16% P2O5) or Diammonium Phosphate (DAP 18-46-0). Incorporate into soil before transplanting.")
        fertilizer_amount['Phosphorus'] = round((0.2 - soil_data['Phosphorus']) * 500, 2)
    elif soil_data['Phosphorus'] < 0.3:
        recommendations.append("Moderate Phosphorus deficiency. Rock Phosphate is an organic alternative.")
        fertilizer_amount['Phosphorus'] = round((0.3 - soil_data['Phosphorus']) * 350, 2)
    
    if soil_data['Potassium'] < 0.4:
        recommendations.append("Apply Muriate of Potash (KCl 60% K2O) or Sulfate of Potash (K2SO4 50% K2O). Best applied at panicle initiation stage.")
        fertilizer_amount['Potassium'] = round((0.4 - soil_data['Potassium']) * 400, 2)
    elif soil_data['Potassium'] < 0.5:
        recommendations.append("Moderate Potassium deficiency. Banana stem compost can be an organic supplement.")
        fertilizer_amount['Potassium'] = round((0.5 - soil_data['Potassium']) * 250, 2)
    
    # Fertility index consideration
    if soil_data['Fertility_Index'] < 6.5:
        recommendations.append("Incorporate Organic Compost, Farmyard Manure (FYM), or Vermicompost to enhance soil fertility. Helps in improving soil structure and water retention.")
    
    return {"Recommendations": recommendations, "Fertilizer Amount (kg/ha)": fertilizer_amount}

# Example usage
if __name__ == "__main__":
    result = recommend_fertilizer()
    print(result)
