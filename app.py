
import streamlit as st
import pickle
import pandas as pd
st.title("Public Transportation Delay Prediction")

weather = st.selectbox(
    "Select Weather Condition",
    ["Clear", "Cloudy", "Fog", "Rain", "Snow", "Storm"]
)

traffic = st.slider("Traffic Congestion Index", 0, 100)

peak_hour = st.selectbox("Peak Hour", ["Yes", "No"])

holiday = st.selectbox("Holiday", ["Yes", "No"])

model = pickle.load(open("model.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))

if st.button("Predict"):

    input_data = pd.DataFrame([[0] * len(columns)], columns=columns)

    input_data["traffic_congestion_index"] = traffic

    if peak_hour == "Yes":
        input_data["peak_hour"] = 1

    if holiday == "Yes":
        input_data["holiday"] = 1

    weather_column = f"weather_condition_{weather}"

    if weather_column in input_data.columns:
        input_data[weather_column] = 1

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("Transport is likely to be delayed.")
    else:
        st.success("Transport is likely to arrive on time.")