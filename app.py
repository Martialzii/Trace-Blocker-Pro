import hmac
import os
import urllib.parse

import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

# --- Configuration (set as environment variables, never hardcode) ---
ACCESS_KEY = os.environ.get("STORM_ACCESS_KEY", "")
PAYMENT_PHONE = os.environ.get("STORM_PAYMENT_PHONE", "")
PAYPAL_EMAIL = os.environ.get("STORM_PAYPAL_EMAIL", "")
SUPPORT_EMAIL = os.environ.get("STORM_SUPPORT_EMAIL", "")


def access_granted(code: str) -> bool:
    """True only if a key is configured and the entered code matches it (constant-time compare)."""
    return bool(ACCESS_KEY) and hmac.compare_digest(code.encode(), ACCESS_KEY.encode())


st.set_page_config(page_title="Company X: STORM Suite", layout="wide")
st.title("🧪 Resourceful Kinetic Utility (v2.0.0)")
st.markdown("Stochastic engine for molecular simulation.")

# --- Sidebar: access and payment (one block only) ---
st.sidebar.header("🔐 Client Access Portal")
access_code = st.sidebar.text_input("Enter Transaction ID / Access Key", type="password")

st.sidebar.markdown("---")
st.sidebar.info("💳 **Payment Options**")
st.sidebar.write("To unlock the STORM Engine ($120 / KES 15,500):")
if PAYMENT_PHONE:
    st.sidebar.write("🟢 **M-Pesa (Local)**")
    st.sidebar.warning(f"Pochi: **{PAYMENT_PHONE}**")
if PAYPAL_EMAIL:
    st.sidebar.write("🔵 **PayPal (Global)**")
    query = urllib.parse.urlencode({
        "cmd": "_xclick", "business": PAYPAL_EMAIL, "amount": "120.00",
        "currency_code": "USD", "item_name": "CompanyX_STORM_Suite_License"})
    st.sidebar.markdown(f"[Click here to Pay $120 via PayPal](https://www.paypal.com/cgi-bin/webscr?{query})")
if SUPPORT_EMAIL:
    st.sidebar.markdown("---")
    st.sidebar.write(f"✉️ **Support:** {SUPPORT_EMAIL}")

# --- Access gate ---
if access_granted(access_code):
    st.sidebar.success("✅ Access Granted: Professional Tier")

    st.sidebar.header("Input Parameters")
    k = st.sidebar.slider("Reaction Rate Constant (k)", 0.01, 2.0, 0.5)
    n_init = st.sidebar.number_input("Initial Molecular Count", 10, 5000, 500)
    t_max = st.sidebar.slider("Max Simulation Time (s)", 10, 500, 100)

    if st.button("Execute Simulation"):
        st.markdown("---")
        st.markdown("### 🧬 Company X: Scientific Analysis Suite")
        st.success("🌀 STORM Predictive Engine: Active")

        t, n = [0.0], [n_init]
        while n[-1] > 0 and t[-1] < t_max:
            propensity = k * n[-1]
            if propensity <= 0:
                break
            dt = -np.log(np.random.random()) / propensity
            t.append(t[-1] + dt)
            n.append(n[-1] - 1)

        fig, ax = plt.subplots(figsize=(10, 4))
        ax.step(t, n, where="post", color="#00FFAA", linewidth=2)
        ax.set_xlabel("Time (s)")
        ax.set_ylabel("Molecular Quantity")
        ax.set_title("Stochastic Decay Profile (A -> Product)")
        ax.grid(True, alpha=0.2)
        st.pyplot(fig)
        st.success(f"Execution Successful: {len(n) - 1} molecular events tracked.")
else:
    st.warning("🔒 **System Locked**: Please enter a valid Access Key to use the STORM Engine.")
    if not ACCESS_KEY:
        st.caption("Server note: STORM_ACCESS_KEY is not set, so the engine stays locked.")
    st.write("Secure scientific analysis requires a professional license.")

st.markdown("---")
st.caption("Authorized by: Cyrus Sifa | Company X Systems")
