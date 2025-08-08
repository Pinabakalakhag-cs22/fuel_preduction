import streamlit as st 
import pandas as pd 
import joblib

model = joblib.load('linear_regression_model.pkl')

st.title('Aircarft Fuel Consumption Predictor')

Flight_distance = st.number_input('Fight Distance(km)')
Number_of_passengers = st.number_input('Number pf Passegeners')
Flight_duration = st.number_input('Flight Duration (hours)')
Aircraft_type= st.selectbox('Aircraft Type',['type1','type2','type3'])

input_data = pd.DataFrame({
    'Flight_Distance': [Flight_distance],
    'Number_of_Passengers': [Number_of_passengers],
    'Flight_duration' : [Flight_duration],
    'Aircraft_type_type1' : [1 if Aircraft_type== 'type1' else 0],
    'Aircraft_type_type2' : [1 if Aircraft_type== 'type2' else 0],
    'Aircraft_type_type3' : [1 if Aircraft_type== 'type3' else 0]
    })
if st.button ('predict'):
    fuel_consumption = model.predict(input_data)
    st.write(f'Estimated Fuel Consumption : {fuel_consumption[0]:.2f}liters')

