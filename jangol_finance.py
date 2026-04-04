import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# --- 1. Finance Branding ---
st.set_page_config(page_title="Jangol: Finance STORM", layout="wide", page_icon="💹")
st.title("💹 Jangol: Finance STORM (Liquidity Engine)")
st.subheader("Stochastic Volatility & Liquidity Simulation (v1.0.0)")

# --- 2. Security (Re-using your Master Key) ---
VALID_KEYS = {"STORM2026": "Master Admin", "FIN-NBO-001": "Nairobi Trader"}
st.sidebar.header("🔐 Access Portal")
access_code = st.sidebar.text_input("License Key", type="password")

if access_code in VALID_KEYS:
    # --- 3. Finance Parameters ---
    st.sidebar.markdown("---")
    st.sidebar.header("📈 Market Inputs")
    volatility = st.sidebar.slider("Volatility Factor (σ)", 0.01, 2.0, 0.4)
    volume_init = st.sidebar.number_input("Initial Liquidity (Order Vol)", 100, 10000, 1000)
    
    if st.button("Simulate Market Shock"):
        st.markdown("### 📊 Liquidity Depletion Profile")
        
        # Core Jangol Stochastic Logic (The "Secret Sauce")
        t, v = [0.0], [volume_init]
        while v[-1] > 0 and t[-1] < 100:
            propensity = volatility * v[-1]
            dt = -np.log(np.random.random()) / propensity
            t.append(t[-1] + dt)
            v.append(v[-1] - 1)

        # 4. Visualization
        fig, ax = plt.subplots(figsize=(10, 4), facecolor='#0E1117')
        ax.plot(t, v, color='#FF5555', linewidth=2) # Red for Finance
        ax.set_facecolor('#0E1117')
        ax.set_xlabel("Time (s)")
        ax.set_ylabel("Remaining Liquidity")
        ax.set_title("Flash-Crash Stochastic Simulation", color='white')
        st.pyplot(fig)
        st.warning("⚠️ Market Risk Alert: High volatility detected in simulation.")

else:
    st.sidebar.error("Valid Finance License Required.")

st.divider()
st.caption("© 2026 Jangol Systems | Nairobi Finance Module | Lead: Cyrus Sifa")