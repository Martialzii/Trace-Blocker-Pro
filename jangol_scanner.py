Set-Content -Path "jangol_scanner.py" -Value 'import streamlit as st
import pandas as pd

st.title("JANGOL: Smart Barcode Scanner")
st.write("Scan an item to update the STORM Inventory.")

# The "Input Box" that waits for the Barcode Scanner
barcode_input = st.text_input("READY TO SCAN...", placeholder="Place cursor here and scan", key="scanner")

if barcode_input:
    st.success(f"ITEM DETECTED: {barcode_input}")
    # Logic to check if item is in Ledger
    st.info(f"Inventory Adjusted: {barcode_input} added to SDG 12 tracking.")
    
    # Placeholder for database update
    # update_ledger(barcode_input)'