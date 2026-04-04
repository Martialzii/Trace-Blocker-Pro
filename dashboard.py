import streamlit as st
import pandas as pd
import time

# --- 1. PRIVATE ACCESS LOCK ---
st.set_page_config(page_title="Company X | Private Ledger", layout="wide")

st.sidebar.title("🔐 Security Portal")
access_key = st.sidebar.text_input("Enter License Key", type="password")

if access_key != "KE-2026-X":
    st.title("🔒 Company X: Secure Asset Monitor")
    st.warning("Please enter your private license key in the sidebar to view live data.")
    st.stop() # This stops the rest of the code from running until the key is right

# --- 2. GLOBAL ASSET LOGIC (Your Private Value) ---
st.title("📊 Company X: Live Ledger")
st.info("System Status: 🟢 AUTHENTICATED | Connected to Nairobi Forex")

# (The rest of your working dashboard code goes here...)
if 'data' not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=['Time', 'Price_KES'])

unit_price_usd = st.sidebar.number_input("Unit Price (USD)", value=15.50)
fx_rate = st.sidebar.slider("Forex Rate (KES/USD)", 125.0, 135.0, 129.75)

placeholder = st.empty()
while True:
    with placeholder.container():
        current_kes = unit_price_usd * fx_rate
        new_entry = pd.DataFrame({'Time': [time.strftime('%H:%M:%S')], 'Price_KES': [current_kes]})
        
        if st.session_state.data.empty:
            st.session_state.data = new_entry
        else:
            st.session_state.data = pd.concat([st.session_state.data, new_entry], ignore_index=True).tail(20)

        st.metric("Current Asset Value", f"{current_kes:,.2f} KES")
        st.line_chart(st.session_state.data.set_index('Time'))
        time.sleep(3)