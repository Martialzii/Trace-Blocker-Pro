import streamlit as st
import pandas as pd

st.set_page_config(page_title="Company X | Logistics Optimizer", layout="wide")

# --- PRIVATE ACCESS LOCK ---
access_key = st.sidebar.text_input("Enter License Key", type="password")
if access_key != "KE-LOG-2026":
    st.title("🔒 Company X: Logistics Security")
    st.warning("Please enter your Logistics License Key.")
    st.stop()

st.title("🚛 Company X: Dynamic Freight Optimizer")

# --- INPUT PARAMETERS ---
st.sidebar.header("Route & Cost Settings")
route_name = st.sidebar.text_input("Route Name", value="Nairobi - Mombasa")
distance_km = st.sidebar.number_input("Distance (KM)", value=485)
fuel_efficiency = st.sidebar.number_input("Vehicle KM per Liter", value=5.5)

# Market Variables
current_fuel_price = st.sidebar.number_input("Current Fuel Price (KES/L)", value=196.0)
usd_kes_rate = st.sidebar.number_input("USD/KES Exchange Rate", value=130.5)

# --- THE CALCULATION ENGINE (Your Private Math) ---
fuel_needed = distance_km / fuel_efficiency
base_fuel_cost = fuel_needed * current_fuel_price

# We add a 15% "Import Buffer" based on the USD rate for maintenance/parts
forex_buffer = (base_fuel_cost * 0.15) * (usd_kes_rate / 130.0) 
total_operating_cost = base_fuel_cost + forex_buffer

# --- DISPLAY RESULTS ---
col1, col2, col3 = st.columns(3)
col1.metric("Fuel Cost (KES)", f"{base_fuel_cost:,.2f}")
col2.metric("Forex/Parts Buffer", f"{forex_buffer:,.2f}")
col3.metric("TOTAL TRIP COST", f"{total_operating_cost:,.2f}", delta="-2% vs Last Week")

st.info(f"💡 Recommended Quote for {route_name}: KES {total_operating_cost * 1.3:,.2f} (30% Margin)")