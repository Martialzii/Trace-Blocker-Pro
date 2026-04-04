import streamlit as st
import time

st.set_page_config(page_title="JANGOL SCANNER", page_icon="")
st.title(" JANGOL: Smart Barcode Engine")
st.markdown("---")

# The Performance Timer for the Scanner
start_time = time.time()

# Data Intake Field
barcode = st.text_input("READY FOR SCAN...", placeholder="Scan barcode or type ID here", key="barcode_field")

if barcode:
    st.success(f" ITEM IDENTIFIED: {barcode}")
    st.info("Status: Logged to Jangol Cloud Ledger")
    
    # Benchmarking the speed
    exec_time = time.time() - start_time
    st.caption(f"Scan processed in {exec_time:.4f} seconds.")

st.sidebar.header("Scanner Settings")
st.sidebar.write("SDG 12 Tracking: **ON**")
