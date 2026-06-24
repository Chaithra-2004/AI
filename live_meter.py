import streamlit as st
import time
import pandas as pd
import numpy as np
import altair as alt

def show_live_meter():
    st.header("🔴 Real-Time Live Smart Meter")
    st.write("This interactive dashboard simulates a live real-time smart meter. The AI Agent continuously monitors energy consumption to predict peaks and optimize usage by scheduling appliances.")
    
    # Initialize session state for real-time simulation
    if 'live_data' not in st.session_state:
        st.session_state.live_data = pd.DataFrame(columns=["time", "Real Usage", "Optimized by AI"])
        st.session_state.start_time = time.time()
        st.session_state.running = False

    # Start and Stop Controls
    col_start, col_stop, _ = st.columns([1, 1, 3])
    with col_start:
        if st.button("▶️ Start Live Meter", type="primary"):
            st.session_state.running = True
            # Optional: clear past data on start
            st.session_state.live_data = pd.DataFrame(columns=["time", "Real Usage", "Optimized by AI"])
            st.session_state.start_time = time.time()
            st.rerun()
            
    with col_stop:
        if st.button("⏹️ Stop Live Meter"):
            st.session_state.running = False
            st.rerun()

    # Load baseline info
    try:
        base_data = pd.read_csv("energy_data.csv")
        mean_usage = base_data['energy_kwh'].mean() 
        std_usage = base_data['energy_kwh'].std()
    except Exception:
        mean_usage = 1.5
        std_usage = 0.5
        
    peak_threshold = mean_usage + std_usage * 1.5

    # If running, do one step of simulation
    if st.session_state.running:
        current_time = pd.Timestamp.now().strftime('%H:%M:%S')
        elapsed = time.time() - st.session_state.start_time
        
        # Simulate a daily cycle where every 60 seconds is 24 hours
        cycle_time = (elapsed % 60) / 60 * 24 
        
        # Simulated raw usage pattern with some noise
        # Highest peaks around hour 18 (6 PM) and 8 (8 AM)
        raw_usage = mean_usage + np.sin((cycle_time - 12) * (np.pi / 12)) * std_usage * 1.5 + np.random.normal(0, 0.3)
        raw_usage = max(0.1, raw_usage)
        
        # AI Agent Analysis & Optimization
        is_peak = raw_usage > peak_threshold
        # AI prediction for the next hour (simulated)
        prediction_next = raw_usage + np.random.normal(0, 0.2)
        
        optimized_usage = raw_usage
        agent_action = "✅ AI Agent monitoring standard usage. Consumption is within normal limits."
        action_severity = "success"
        
        if is_peak or prediction_next > peak_threshold:
            # AI steps in to optimize
            optimized_usage = raw_usage * 0.65  # Cut usage by 35%
            agent_action = f"⚠️ AI PREDICTION ALERT: Peak Hour Detected ({raw_usage:.2f} kW). AI Agent automatically postponed Washer/Dryer and toggled AC to Eco-Mode. Optimized to {optimized_usage:.2f} kW."
            action_severity = "error"

        # Save to state
        new_row = {"time": current_time, "Real Usage": raw_usage, "Optimized by AI": optimized_usage}
        st.session_state.live_data = pd.concat([st.session_state.live_data, pd.DataFrame([new_row])], ignore_index=True)
        
        # Keep trailing window of 30 points
        if len(st.session_state.live_data) > 30:
            st.session_state.live_data = st.session_state.live_data.iloc[-30:]

    # Visualizations
    if not st.session_state.live_data.empty:
        latest = st.session_state.live_data.iloc[-1]
        
        # Metrics Display
        col1, col2, col3 = st.columns(3)
        col1.metric("Current Real Usage", f"{latest['Real Usage']:.2f} kW")
        
        # Show predicted if running, else static
        pred_val = latest['Real Usage'] + np.random.normal(0, 0.2) if st.session_state.running else latest['Real Usage']
        col2.metric("AI Prediction (Next Hr)", f"{pred_val:.2f} kW")
        
        delta_val = latest['Optimized by AI'] - latest['Real Usage']
        col3.metric("AI Optimized Usage", f"{latest['Optimized by AI']:.2f} kW", f"{delta_val:.2f} kW Saved", delta_color="inverse")

        # Display AI Action Status
        if st.session_state.running:
            if action_severity == "error":
                st.error(agent_action)
            else:
                st.success(agent_action)
        else:
            st.info("Live simulation stopped.")

        # Chart Display
        df_melted = st.session_state.live_data.melt(id_vars=['time'], value_vars=['Real Usage', 'Optimized by AI'], 
                                                    var_name='Metrics', value_name='Power Consumption (kW)')
        
        chart = alt.Chart(df_melted).mark_line(point=True).encode(
            x=alt.X('time:N', title='Timeline (Updates)'),
            y=alt.Y('Power Consumption (kW):Q', title='Power (kW)'),
            color=alt.Color('Metrics:N', scale=alt.Scale(domain=['Real Usage', 'Optimized by AI'], range=['#FF4B4B', '#00CC96']))
        ).properties(height=350, title="Real-Time Energy Pattern & AI Optimization")
        
        st.altair_chart(chart, use_container_width=True, theme="streamlit")

    # Continue the loop if running
    if st.session_state.running:
        time.sleep(1)
        st.rerun()

