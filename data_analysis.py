import streamlit as st
import pandas as pd

def show_analysis():

    st.header("Energy Usage Analysis")

    data = pd.read_csv("energy_data.csv")

    # Hourly energy usage
    hourly_usage = data.groupby("hour")["energy_kwh"].sum()

    st.subheader("Hourly Energy Usage")

    st.line_chart(hourly_usage)

    # Appliance energy usage
    appliance_usage = data.groupby("appliance")["energy_kwh"].sum()

    st.subheader("Energy Usage by Appliance")

    st.bar_chart(appliance_usage)