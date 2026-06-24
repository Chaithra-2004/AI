import streamlit as st
import pandas as pd

# -----------------------------
# Electricity Slab Calculation
# -----------------------------
def calculate_bill(units):

    cost = 0

    if units <= 100:
        cost = units * 4

    elif units <= 200:
        cost = (100 * 4) + (units - 100) * 6

    elif units <= 400:
        cost = (100 * 4) + (100 * 6) + (units - 200) * 8

    else:
        cost = (100 * 4) + (100 * 6) + (200 * 8) + (units - 400) * 10

    return cost


# -----------------------------
# Main User Input Page
# -----------------------------
def show_user_input():

    st.header("⚡ Smart Electricity Usage Analyzer")

    st.subheader("🏠 Enter Your Appliance Usage")

    # Appliance usage questions

    ac_hours = st.slider("AC usage per day (hours)", 0, 24, 6)

    tv_hours = st.slider("TV usage per day (hours)", 0, 12, 3)

    bulbs = st.slider("Number of bulbs in house", 0, 20, 6)

    bulb_hours = st.slider("Average bulb usage (hours)", 0, 24, 6)

    fridge = st.selectbox(
        "Do you have a refrigerator?",
        ["Yes (runs all day)", "No"]
    )

    laptop_hours = st.slider("Laptop / Computer usage (hours)", 0, 12, 4)

    washing = st.selectbox(
        "Do you use washing machine?",
        ["No", "Yes"]
    )

    if washing == "Yes":
        washing_times = st.slider(
            "How many times per week?",
            1, 14, 4
        )
    else:
        washing_times = 0

    dishwasher = st.selectbox(
        "Do you use dishwasher?",
        ["No", "Yes"]
    )

    if dishwasher == "Yes":
        dishwasher_times = st.slider(
            "Dishwasher usage per week",
            1, 14, 3
        )
    else:
        dishwasher_times = 0

    ev = st.selectbox(
        "Do you have electric vehicle?",
        ["No", "Yes"]
    )

    if ev == "Yes":
        ev_hours = st.slider(
            "EV charging hours per day",
            0, 10, 2
        )
    else:
        ev_hours = 0

    # ---------------------------------
    # Generate Energy Analysis
    # ---------------------------------

    if st.button("Generate Energy Analysis"):

        # Energy consumption (kWh/day)
        data = {
            "AC": ac_hours * 1.5,
            "TV": tv_hours * 0.12,
            "Bulbs": bulbs * 0.01 * bulb_hours,
            "Refrigerator": 1.5 if fridge == "Yes (runs all day)" else 0,
            "Laptop": laptop_hours * 0.05,
            "Washing Machine": (washing_times / 7) * 0.8,
            "Dishwasher": (dishwasher_times / 7) * 1,
            "EV Charging": ev_hours * 2
        }

        df = pd.DataFrame(
            list(data.items()),
            columns=["Appliance", "Energy (kWh/day)"]
        )

        # -----------------------------
        # Energy Graph
        # -----------------------------

        st.subheader("📊 Appliance Energy Consumption")

        st.bar_chart(df.set_index("Appliance"))

        # -----------------------------
        # Energy Calculation
        # -----------------------------

        daily_units = df["Energy (kWh/day)"].sum()

        monthly_units = daily_units * 30

        st.subheader("⚡ Energy Usage")

        col1, col2 = st.columns(2)

        col1.metric("Daily Units", round(daily_units, 2))
        col2.metric("Monthly Units", round(monthly_units, 2))

        # -----------------------------
        # Electricity Bill
        # -----------------------------

        bill = calculate_bill(monthly_units)

        st.subheader("💰 Estimated Electricity Bill")

        st.metric("Estimated Monthly Bill", f"₹ {round(bill,2)}")

        # -----------------------------
        # Carbon Footprint
        # -----------------------------

        carbon = monthly_units * 0.82

        st.subheader("🌍 Carbon Footprint")

        st.metric("Monthly CO₂ Emission", f"{round(carbon,2)} kg")

        # -----------------------------
        # Smart Suggestions
        # -----------------------------

        st.subheader("⚡ Smart Energy Suggestions")

        if ac_hours > 8:
            st.warning(
                "AC usage is high. Reducing AC usage can significantly reduce electricity cost."
            )

        if bulbs > 10:
            st.info(
                "Too many bulbs are used. Consider switching to LED bulbs or reducing usage."
            )

        if tv_hours > 6:
            st.info(
                "Reducing TV usage can slightly reduce electricity consumption."
            )

        if washing_times > 7:
            st.warning(
                "Washing machine usage is high. Try reducing washing frequency."
            )

        if dishwasher_times > 7:
            st.warning(
                "Dishwasher usage is high. Consider reducing usage."
            )

        if ev_hours > 4:
            st.warning(
                "EV charging for long hours increases electricity bill."
            )

        # -----------------------------
        # Savings Calculation
        # -----------------------------

        st.subheader("💡 Potential Cost Savings")

        savings_data = {}

        if ac_hours > 4:
            reduced_units = (ac_hours - 4) * 1.5 * 30
            saved = calculate_bill(monthly_units) - calculate_bill(monthly_units - reduced_units)
            savings_data["Reduce AC Usage"] = saved

        if tv_hours > 4:
            reduced_units = (tv_hours - 4) * 0.12 * 30
            saved = calculate_bill(monthly_units) - calculate_bill(monthly_units - reduced_units)
            savings_data["Reduce TV Usage"] = saved

        if bulbs > 8:
            reduced_units = (bulbs - 8) * 0.01 * bulb_hours * 30
            saved = calculate_bill(monthly_units) - calculate_bill(monthly_units - reduced_units)
            savings_data["Reduce Bulb Usage"] = saved

        if ev_hours > 3:
            reduced_units = (ev_hours - 3) * 2 * 30
            saved = calculate_bill(monthly_units) - calculate_bill(monthly_units - reduced_units)
            savings_data["Reduce EV Charging"] = saved

        if savings_data:

            savings_df = pd.DataFrame(
                list(savings_data.items()),
                columns=["Suggestion", "Savings (₹)"]
            )

            st.bar_chart(savings_df.set_index("Suggestion"))

            for k, v in savings_data.items():
                st.success(f"If you follow '{k}', you could save approximately ₹{round(v,2)} per month.")