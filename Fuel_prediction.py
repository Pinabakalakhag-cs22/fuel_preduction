import streamlit as st
import pandas as pd
import joblib



# Load the trained model
model = joblib.load('aircraft_fuel_consumption.pkl')

# Streamlit app
st.title('Aircraft Fuel Consumption Predictor')

# Input fields
flight_distance = st.number_input('Flight Distance (km)')
number_of_passengers = st.number_input('Number of Passengers')
flight_duration = st.number_input('Flight Duration (hours)')
aircraft_type = st.selectbox('Aircraft Type', ['Type1', 'Type2', 'Type3']) # Adjust as per your types

# Create a DataFrame for prediction
input_data = pd.DataFrame({
'Flight_Distance': [flight_distance],
'Number_of_Passengers': [number_of_passengers],
'Flight_Duration': [flight_duration],
'Aircraft_Type_Type1': [1 if aircraft_type == 'Type1' else 0],
'Aircraft_Type_Type2': [1 if aircraft_type == 'Type2' else 0],
'Aircraft_Type_Type3': [1 if aircraft_type == 'Type3' else 0]
})

# Predict fuel consumption
if st.button('Predict'):
    fuel_consumption = model.predict(input_data)
    st.write(f'Estimated Fuel Consumption: {fuel_consumption[0]:.2f} liters')