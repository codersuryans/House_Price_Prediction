import streamlit as st
import numpy as np
import pandas as pd
import pickle

df = pickle.load(open('data.pkl', 'rb'))
pipe = pickle.load(open('Model.pkl', 'rb'))

# Colored title
st.markdown("<h1 style='color: teal;'>House Price Prediction</h1>", unsafe_allow_html=True)

location = st.selectbox("Enter The Location", df['location'].unique())

total_sqrt = st.text_input("Enter the Total Sqrt")

bath = st.text_input("Enter the Bathroom number")

Bhk = st.text_input("Enter the Bhk")

if st.button("Predict"):
    price = pipe.predict([[location, total_sqrt, bath, Bhk]])

    # Colored result
    st.markdown(f"<h2 style='color: green;'>The price is $ {price[0]}</h2>", unsafe_allow_html=True)
