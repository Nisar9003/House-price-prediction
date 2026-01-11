import streamlit as st
import pandas as pd
import numpy as np
import pickle

st.set_page_config(page_title="House Price Prediction", layout="centered")

st.title("🏠 House Price Prediction")
st.write("Enter house details to predict price")

# Load trained objects
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))

# -------- USER INPUT FORM --------
st.subheader("House Details")

bedrooms = st.number_input("Bedrooms", min_value=0, step=1)
bathrooms = st.number_input("Bathrooms", min_value=0.0, step=0.5)
sqft_living = st.number_input("Living Area (sqft)", min_value=0)
sqft_lot = st.number_input("Lot Area (sqft)", min_value=0)
floors = st.number_input("Floors", min_value=0.0, step=0.5)
sqft_above = st.number_input("Sqft Above", min_value=0)
yr_built = st.number_input("Year Built", min_value=1800, max_value=2026)


city = st.text_input("City")
statezip = st.text_input("State Zip")
country = st.text_input("Country")

# -------- PREDICTION --------
if st.button("Predict House Price"):
    input_dict = {
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "sqft_living": sqft_living,
        "sqft_lot": sqft_lot,
        "floors": floors,
        "sqft_above": sqft_above,
        "yr_built": yr_built,
        "city": city,
        "statezip": statezip,
        "country": country
    }

    input_df = pd.DataFrame([input_dict])

    # One-hot encoding
    input_df = pd.get_dummies(input_df)

    # Align columns with training
    input_df = input_df.reindex(columns=columns, fill_value=0)

    # Scaling
    input_scaled = scaler.transform(input_df)

    # Prediction
    prediction = model.predict(input_scaled)[0]

    st.success(f"💰 Predicted House Price: {prediction:,.2f}")

