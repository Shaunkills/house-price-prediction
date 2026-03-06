import streamlit as st
import numpy as np
import pickle

# Load model
model = pickle.load(open("Linear Regression.pkl", "rb"))

st.title("🏠 House Price Prediction")

st.write("Enter house details below:")

# Inputs
area = st.number_input("Area (sqft)", 500, 10000)
bedrooms = st.slider("Bedrooms", 1, 10)
bathrooms = st.slider("Bathrooms", 1, 5)
stories = st.slider("Stories", 1, 4)
parking = st.slider("Parking", 0, 4)

mainroad = st.selectbox("Main Road Access", ["Yes","No"])
guestroom = st.selectbox("Guest Room", ["Yes","No"])
basement = st.selectbox("Basement", ["Yes","No"])
airconditioning = st.selectbox("Air Conditioning", ["Yes","No"])
prefarea = st.selectbox("Preferred Area", ["Yes","No"])

# Convert categorical to numeric
def yn(x):
    return 1 if x=="Yes" else 0

input_data = np.array([[
    area, bedrooms, bathrooms, stories, parking,
    yn(mainroad), yn(guestroom), yn(basement),
    0,  # hotwaterheating (set default if not used)
    yn(airconditioning),
    yn(prefarea),
    0,0  # furnishingstatus encoded cols
]])

# Predict
if st.button("Predict Price"):
    prediction = model.predict(input_data)[0]
    st.success(f"Estimated House Price: ₹ {prediction:,.2f}")
