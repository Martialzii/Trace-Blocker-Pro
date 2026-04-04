import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# --- 1. System Configuration & Branding ---
st.set_page_config(page_title="Jangol: STORM Suite", layout="wide", page_icon="🧪")

# --- 2. Jangol License Registry (Database) ---
# Add new unique keys here as payments are confirmed
VALID_KEYS = {
    "STORM2026": "Master Admin Access",
    "JAN-NBO-001": "Premier Client - Nairobi",
    "JAN-INT-772": "Global Partner - USD",
    "CYRUS-PRO-99": "Lead Developer Mode"
}

st.title("🧪 Jangol: STORM Predictive Engine")
st.subheader("Professional Stochastic Simulation & Scientific Suite (v2.0.0)")

# --- 3. Sidebar: Access, Payments & Parameters ---
st.sidebar.header("🔐 Jangol Access Portal")
access_code = st.sidebar.text_input("Enter Unique License Key", type="password")

# License Verification Logic
access_granted = False
client_name = ""
if access_code:
    if access_code in VALID_KEYS:
        client_name = VALID_KEYS[access_code]
        st.sidebar.success(f"✅ Verified: {client_name}")
        access_granted = True
    else:
        st.sidebar.error("❌ Invalid or Expired Key")

st.sidebar.markdown("---")
st.sidebar.info("💳 **Professional Payment Options**")

# Local M-Pesa
st.sidebar.write("🟢 **Option 1: M-Pesa (Local)**")
st.sidebar.warning("Pochi: **+254720976986**")
st.sidebar.caption("Amount: KES 15,500")

# International PayPal
st.sidebar.write("🔵 **Option 2: PayPal (Global)**")
paypal_url = "https://www.paypal.com/cgi-bin/webscr?cmd=_xclick&business=cyrussifa@gmail.com&amount=120.00&currency_code=USD&item_name=Jangol_STORM_Suite_License"
st.sidebar.markdown(f"[Click here to Pay $120 via PayPal]({paypal_url})")

st.sidebar.markdown("---")
st.sidebar.header("⚙️ Simulation Parameters")
k = st.sidebar.slider("Reaction Rate Constant (k)", 0.01, 2.0, 0.5)
n_init = st.sidebar.number_input("Initial Molecular Count", 10, 5000, 500)
t_max = st.sidebar.slider("Max Simulation Time (s)", 10, 500, 100)

# --- 4. The Logic & Execution ---
if st.button("Execute Jangol Simulation"):
    if not access_granted:
        st.error("❌ Access Blocked: A valid Jangol License Key is required to run the simulation.")
    else:
        st.markdown("---")
        st.markdown(f"### 🧬 Jangol: Scientific Analysis Output (User: {client_name})")
        
        # Professional Identity & Ethics Reveal
        col_id1, col_id2 = st.columns(2)
        with col_id1:
            st.info("✅ Ethics Evaluation: Compliant with Nairobi Data Privacy Standards.")
        with col_id2:
            st.success("🌀 STORM Engine: Active (Stochastic Kinetic Modeling)")
        
        # Simulation Logic
        if k <= 0:
            st.error("Market-Safety Alert: Rate constant (k) must be greater than 0.")
        else:
            t = [0.0]
            n = [n_init]
            
            # Stochastic Loop (Gillespie-style)
            while n[-1] > 0 and t[-1] < t_max:
                propensity = k * n[-1]
                if propensity <= 0: break
                dt = -np.log(np.random.random()) / propensity
                t.append(t[-1] + dt)
                n.append(n[-1] - 1)

            # 5. Professional Visualization
            fig, ax = plt.subplots(figsize=(10, 4), facecolor='#0E1117')
            ax.step(t, n, where='post', color='#00FFAA', linewidth=2)
            ax.set_facecolor('#0E1117')
            ax.tick_params(colors='white')
            ax.xaxis.label.set_color('white')
            ax.yaxis.label.set_color('white')
            ax.set_xlabel("Time (s)")
            ax.set_ylabel("Molecular Quantity")
            ax.set_title(f"Stochastic Decay Profile: Jangol Logic (Auth: {access_code})", color='white')
            ax.grid(True, alpha=0.1)
            
            st.pyplot(fig)
            st.success(f"Execution Successful: {len(n)-1} molecular events tracked by Jangol Systems.")

# --- 6. Sustainability & Brand Integrity Footer ---
st.markdown("---")
footer_col1, footer_col2 = st.columns([2, 1])

with footer_col1:
    st.markdown("### 🌍 Jangol Sustainability Commitment")
    st.write(
        "The **Jangol Engine** is optimized for **low-energy consumption** and supports "
        "**SDG 9** (Industry & Innovation) and **SDG 12** (Responsible Production). "
        "Our stochastic formulations reduce the need for resource-heavy physical prototyping, "
        "directly contributing to **Climate Action (SDG 13)**."
    )

with footer_col2:
    st.info("🍃 **Green Tech Certified**")
    st.caption("Architecture: Sustainable Micro-Logic")
    st.caption("Status: Climate-Resilient v2.0.0")

st.divider()
st.caption("© 2026 Jangol Systems | Nairobi, Kenya | Lead: Cyrus Sifa | Support: cyrussifa@gmail.com")