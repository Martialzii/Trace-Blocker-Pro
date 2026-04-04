Set-Content -Path "jangol_admin.py" -Value 'import hashlib
import streamlit as st

def generate_key(user_info):
    # A "Secret Salt" that only Cyrus Sifa knows
    secret_salt = "JANGOL_STORM_2026_SECURE"
    raw_string = f"{user_info}{secret_salt}"
    # Generate a unique hash and take the first 12 characters
    unique_hash = hashlib.sha256(raw_string.encode()).hexdigest().upper()
    return f"STORM-{unique_hash[:4]}-{unique_hash[4:8]}-{unique_hash[8:12]}"

st.title("JANGOL: License Key Generator")
user = st.text_input("Enter Client Name or Email:")

if st.button("Generate License"):
    key = generate_key(user)
    st.success(f"Generated Key for {user}:")
    st.code(key)
    st.warning("Save this in your Client Ledger immediately!")'