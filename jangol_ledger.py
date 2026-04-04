Set-Content -Path "jangol_ledger.py" -Value 'import streamlit as st
import pandas as pd
import datetime

# --- Jangol Systems: Client & Impact Ledger ---
st.set_page_config(page_title="Jangol: Client Ledger", page_icon="📋")
st.title("📋 Jangol Systems: Client Ledger")

# 1. Sales Entry
with st.expander("➕ Register New Sale"):
    client = st.text_input("Client Name")
    industry = st.selectbox("Industry", ["Scientific STORM", "Finance STORM", "Enterprise Bundle"])
    amount = st.number_input("Amount (KES)", value=15500)
    key_assigned = st.text_input("License Key Assigned")
    if st.button("Log Sale"):
        st.success(f"Sale Logged for {client} - {datetime.date.today()}")

# 2. SDG 12 Impact Tracker
st.divider()
st.subheader("🌍 Sustainability (SDG 12) Report")
col1, col2 = st.columns(2)
with col1:
    sims_run = st.number_input("Total Digital Simulations Run", min_value=1)
    waste_saved = sims_run * 0.5 # Estimate: 0.5kg of waste saved per simulation
    st.metric("Waste Prevented (kg)", f"{waste_saved} kg")
with col2:
    paper_saved = sims_run * 5 # Estimate: 5 pages per manual report
    st.metric("Paper Saved (Pages)", paper_saved)

st.caption("© 2026 Jangol Systems | Internal Operations")'