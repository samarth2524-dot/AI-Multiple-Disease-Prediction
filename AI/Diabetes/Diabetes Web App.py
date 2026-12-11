# -*- coding: utf-8 -*-
"""
Created on Tue Mar 10 15:31:43 2026

@author: Chaitanya Kunjar
"""

import numpy as np
import pickle
import streamlit as st

# Loading the saved model
loaded_model = pickle.load(open('C:/Users/CHAITANYA/Desktop/Project 1/AI/Diabetes/trained_model.sav', 'rb'))

# Creating a function for prediction
def diabetes_prediction(input_data):
    
    # Changing the input data to a NumPy array
    input_data_as_numpy_array = np.asarray(input_data)

    # Reshape the array (For one instance)
    input_data_reshaped = input_data_as_numpy_array.reshape(1, -1)


    # Make prediction
    prediction = loaded_model.predict(input_data_reshaped)
    print(prediction)

    # Print result
    if prediction[0] == 0:
        return "The person is not diabetic"
    else:
        return "The person is diabetic"
    
    
def main():
    # Giving a title
    st.title('Diabetes Prediction Web App')
    
    # Getting the input data from user
    Pregnancies = st.text_input("Number of pregnancies")
    Glucose = st.text_input("Blood glucose level")
    BloodPressure =  st.text_input("Blood pressure level")
    SkinThickness = st.text_input("Skin thickness value")
    Insulin = st.text_input("Insulin level")
    BMI = st.text_input("BMI value")
    DiabetesPedigreeFunction = st.text_input("Diabetes pedigree function value")
    Age = st.text_input("Age of the person")
    
    # Code for prediction
    diagnosis = ''
    
    # Creating a bitton for prediction
    if st.button('Diabetes Test Result'):
        diagnosis = diabetes_prediction((Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age))
    
    st.success(diagnosis)
    
    
if __name__ == '__main__':
    main()