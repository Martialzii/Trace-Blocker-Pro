import hashlib
import hmac
import os

import streamlit as st


def _salt() -> bytes:
    value = os.environ.get("JANGOL_SALT")
    if not value:
        raise RuntimeError("Set the JANGOL_SALT environment variable first.")
    return value.encode()


def generate_key(user_info: str) -> str:
    digest = hmac.new(_salt(), user_info.strip().lower().encode(), hashlib.sha256).hexdigest().upper()
    return f"STORM-{digest[:4]}-{digest[4:8]}-{digest[8:12]}"


st.title("JANGOL: License Key Generator")
user = st.text_input("Enter Client Name or Email:")

if st.button("Generate License"):
    if not user.strip():
        st.error("Enter a client name or email.")
    else:
        st.success(f"Generated Key for {user}:")
        st.code(generate_key(user))
        st.warning("Save this in your Client Ledger immediately!")
