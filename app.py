import streamlit as st
import data_analysis
import optimization
import prediction
import user_input
import login
import live_meter

st.set_page_config(page_title="AI Smart Energy Optimization", layout="wide")

# LOGIN CHECK
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if not st.session_state["logged_in"]:
    login.login_page()
    st.stop()

st.title("⚡ AI Smart Energy Optimization System")

page = st.sidebar.radio(
    "Navigate",
    [
        "Home",
        "User Input",
        "Energy Analysis",
        "Peak Hour Detection",
        "Smart Scheduling",
        "Cost Estimation",
        "AI Prediction",
        "Live Smart Meter"
    ]
)

st.sidebar.write("---")

if st.sidebar.button("Logout"):
    st.sidebar.write(f"👤 Logged in as: {st.session_state['username']}")
    st.session_state["logged_in"] = False
    st.rerun()

# HOME PAGE
if page == "Home":

    st.header("Welcome to the Smart Energy Dashboard")

    st.write("""
    This system analyzes electricity usage and recommends
    smart appliance schedules to reduce electricity bills.
    """)
    
    import pandas as pd
    data = pd.read_csv("energy_data.csv")
    total_energy = data["energy_kwh"].sum()
    peak_hour = data.groupby("hour")["energy_kwh"].sum().idxmax()
    estimated_cost = total_energy * 5
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Energy Used", f"{round(total_energy,2)} kWh")
    col2.metric("Peak Hour", f"{peak_hour}:00")
    col3.metric("Estimated Cost", f"₹{round(estimated_cost,2)}")

    st.subheader("Features")

    st.write("✓ Energy usage analysis")
    st.write("✓ Peak hour detection")
    st.write("✓ Smart appliance scheduling")
    st.write("✓ Electricity cost estimation")
    st.write("✓ AI energy prediction")


# USER INPUT PAGE
elif page == "User Input":
    user_input.show_user_input()


# ENERGY ANALYSIS PAGE
elif page == "Energy Analysis":
    data_analysis.show_analysis()


# PEAK HOUR PAGE
elif page == "Peak Hour Detection":
    optimization.show_peak_hour()


# SMART SCHEDULING PAGE
elif page == "Smart Scheduling":
    optimization.show_schedule()


# COST PAGE
elif page == "Cost Estimation":
    optimization.show_cost()


# AI PREDICTION PAGE
elif page == "AI Prediction":
    prediction.show_prediction()

# LIVE SMART METER PAGE
elif page == "Live Smart Meter":
    live_meter.show_live_meter()


