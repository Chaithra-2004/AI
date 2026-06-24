import streamlit as st
import pandas as pd

data = pd.read_csv("energy_data.csv")
hourly_usage = data.groupby("hour")["energy_kwh"].sum()

def show_schedule():

    st.header("📅 Smart Appliance Scheduling")

    st.write("• Washing Machine → 2:00 PM")
    st.write("• Water Heater → 1:00 PM")
    st.write("• Dishwasher → 10:00 PM")
    st.write("• Air Conditioner → 9:00 PM")



def show_peak_hour():

    st.header("⚡ Peak Hour Detection")

    peak_hour = hourly_usage.idxmax()

    st.error(f"Highest electricity usage occurs at {peak_hour}:00")

    st.warning("⚠ Avoid running heavy appliances during this hour to reduce electricity bills.")

    st.success("💡 Try running appliances during low energy hours to save electricity.")


def show_cost():

    st.header("💰 Electricity Cost Estimation")

    data = pd.read_csv("energy_data.csv")

    total_energy = data["energy_kwh"].sum()

    cost = total_energy * 5

    st.write(f"Estimated Electricity Bill: ₹{round(cost,2)}")

    # Savings calculation
    savings = cost * 0.15

    st.success(f"If you shift appliance usage away from peak hours, you could save about ₹{round(savings,2)}.")

    st.info("💡 Running appliances during low-demand hours helps reduce electricity bills.")