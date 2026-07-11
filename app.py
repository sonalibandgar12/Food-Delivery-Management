import streamlit as st
import pandas as pd
import pickle

pipe = pickle.load(open("pipe.pkl", "rb"))
df = pd.read_csv("final_data.csv")

st.title("Food Delivery Time Prediction")

distance = st.number_input("Distance (km)", min_value=0.0)
weather = st.selectbox("Weather", df["Weather"].unique())
traffic = st.selectbox("Traffic Level", df["Traffic_Level"].unique())
time = st.selectbox("Time of Day", df["Time_of_Day"].unique())
vehicle = st.selectbox("Vehicle Type", df["Vehicle_Type"].unique())
prep = st.number_input("Preparation Time (min)", min_value=0)
experience = st.number_input("Courier Experience (years)", min_value=0.0)

if st.button("Predict"):
    input_df = pd.DataFrame([{
        "Order_ID": 1,
        "Distance_km": distance,
        "Weather": weather,
        "Traffic_Level": traffic,
        "Time_of_Day": time,
        "Vehicle_Type": vehicle,
        "Preparation_Time_min": prep,
        "Courier_Experience_yrs": experience
    }])

    prediction = pipe.predict(input_df)
    st.success(f"Estimated Delivery Time: {prediction[0]:.2f} minutes")
