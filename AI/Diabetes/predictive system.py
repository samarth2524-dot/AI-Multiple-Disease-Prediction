# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import numpy as np
import pickle

# Loading the saved model
loaded_model = pickle.load(open('C:/Users/CHAITANYA/Desktop/Project 1/AI/Diabetes/trained_model.sav', 'rb'))

input_data = (2,197,70,45,543,30.5,0.158,53)

# Changing the input data to a NumPy array
input_data_as_numpy_array = np.asarray(input_data)

# Reshape the array (For one instance)
input_data_reshaped = input_data_as_numpy_array.reshape(1, -1)


# Make prediction
prediction = loaded_model.predict(input_data_reshaped)
print(prediction)

# Print result
if prediction[0] == 0:
    print("The person is not diabetic")
else:
    print("The person is diabetic")