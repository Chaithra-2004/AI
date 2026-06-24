import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

def show_prediction():

    st.header("🔮 AI Energy Prediction")

    data = pd.read_csv("energy_data.csv")

    # Training data
    X = data[["hour"]]
    y = data["energy_kwh"]

    model = LinearRegression()
    model.fit(X, y)

    # User input
    hour = st.slider("Select Hour", 0, 23, 12)

    prediction = model.predict([[hour]])

    st.write(f"Predicted energy usage at {hour}:00 → {prediction[0]:.2f} kWh")

    # 🔹 Add your new code HERE
    hours = np.arange(0,24).reshape(-1,1)
    predictions = model.predict(hours)
    
    st.subheader("Daily Prediction Trend")
    st.line_chart(pd.DataFrame({'Predicted Energy (kWh)': predictions.flatten()}, index=np.arange(0,24)))
