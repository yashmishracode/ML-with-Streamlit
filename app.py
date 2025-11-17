"""
@author: yash mishra

Do --> pip install -r requirements.txt before doing anything
"""

import numpy as np
import pickle
import pandas as pd
import streamlit as st
from PIL import Image

# Load the trained model
pickle_in = open("wine_model.pkl", "rb")
classifier = pickle.load(pickle_in)


def welcome():
    return "Welcome All"


def predict_note_authentication(
    fixed_acidity, volatile_acidity, citric_acid, residual_sugar,
    chlorides, free_sulfur_dioxide, total_sulfur_dioxide, density,
    pH, sulphates, alcohol):

    prediction = classifier.predict([[
        fixed_acidity, volatile_acidity, citric_acid, residual_sugar,
        chlorides, free_sulfur_dioxide, total_sulfur_dioxide, density,
        pH, sulphates, alcohol
    ]])
    return prediction[0]


def main():
    st.title("🍷 Wine Quality Prediction App")

    html_temp = '''
    <div style="background-color:tomato;padding:10px;">
        <h2 style="color:white;text-align:center;">Streamlit Wine Quality ML App</h2>
    </div>
    '''
    st.markdown(html_temp, unsafe_allow_html=True)

    
    fixed_acidity = st.number_input("Fixed Acidity")
    volatile_acidity = st.number_input("Volatile Acidity")
    citric_acid = st.number_input("Citric Acid")
    residual_sugar = st.number_input("Residual Sugar")
    chlorides = st.number_input("Chlorides")
    free_sulfur_dioxide = st.number_input("Free Sulfur Dioxide")
    total_sulfur_dioxide = st.number_input("Total Sulfur Dioxide")
    density = st.number_input("Density")
    pH = st.number_input("pH")
    sulphates = st.number_input("Sulphates")
    alcohol = st.number_input("Alcohol")

    result = ""

    if st.button("Predict"):
        result = predict_note_authentication(
            fixed_acidity, volatile_acidity, citric_acid, residual_sugar,
            chlorides, free_sulfur_dioxide, total_sulfur_dioxide, density,
            pH, sulphates, alcohol
        )
        st.success(f"The predicted wine quality is: {result}")

    if st.button("About"):
        st.text("Let's Learn 🍇")
        st.text("This app predicts wine quality based on its chemical properties.")


if __name__ == '__main__':
    main()
