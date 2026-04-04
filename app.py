import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# --- System Configuration ---
st.set_page_config(page_title="Company X: STORM Suite", layout="wide")
st.title("🧪 Resourceful Kinetic Utility (v2.0.0)")
st.markdown("Professional-grade stochastic engine for molecular simulation.")

# --- Sidebar: Payment & Access Gate ---
st.sidebar.header("🔐 Client Access Portal")
access_code = st.sidebar.text_input("Enter Transaction ID / Access Key", type="password")

st.sidebar.markdown("---")
st.sidebar.info("💳 **Payment Instructions**")
st.sidebar.write("To unlock the STORM Engine ($120 / KES 15,500), please send payment to:")
st.sidebar.warning("Pochi: **+254720976986**")

# --- Logic: The Security Gate ---
# Temporary Master Key for testing: "STORM2026"
if access_code == "STORM2026":
    st.sidebar.success("✅ Access Granted: Professional Tier")
    
    # --- Sidebar Controls ---
    st.sidebar.header("Input Parameters")
    k = st.sidebar.slider("Reaction Rate Constant (k)", 0.01, 2.0, 0.5)
    n_init = st.sidebar.number_input("Initial Molecular Count", 10, 5000, 500)
    t_max = st.sidebar.slider("Max Simulation Time (s)", 10, 500, 100)

    # --- The Execution Logic ---
    if st.button("Execute Simulation"):
        st.markdown("---")
        st.markdown("### 🧬 Company X: Scientific Analysis Suite")
        st.info("✅ Ethics Evaluation: Compliant with Nairobi Data Privacy Standards.")
        st.success("🌀 STORM Predictive Engine: Active")

        # Simulation Logic
        t, n = [0.0], [n_init]
        while n[-1] > 0 and t[-1] < t_max:
            propensity = k * n[-1]
            if propensity <= 0: break
            dt = -np.log(np.random.random()) / propensity
            t.append(t[-1] + dt)
            n.append(n[-1] - 1)

        # Visualization
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.step(t, n, where='post', color='#00FFAA', linewidth=2)
        ax.set_xlabel("Time (s)")
        ax.set_ylabel("Molecular Quantity")
        ax.set_title("Stochastic Decay Profile (A -> Product)")
        ax.grid(True, alpha=0.2)
        st.pyplot(fig)
        st.success(f"Execution Successful: {len(n)-1} molecular events tracked.")
else:
    st.warning("🔒 **System Locked**: Please enter a valid Access Key to use the STORM Engine.")
    st.write("Welcome to the Company X Systems environment. Secure scientific analysis requires a professional license.")
st.markdown("---")
col1, col2 = st.columns([3, 1])
with col2:
    st.write("🖋️ **Certified Digital Signature**")
    st.image("https://upload.wikimedia.org/wikipedia/commons/3/3a/Jon_Kirsch_Signature.png", width=150) # Placeholder signature
    st.caption("Authorized by: Cyrus Sifa")
    st.caption("Lead Tech: Company X Systems")
# --- Sidebar: Multi-Channel Payment Gate ---
st.sidebar.header("🔐 Client Access Portal")
access_code = st.sidebar.text_input("Enter Transaction ID / Access Key", type="password")

st.sidebar.markdown("---")
st.sidebar.info("💳 **Payment Options**")

# Option 1: Local (M-Pesa)
st.sidebar.write("🟢 **Option 1: M-Pesa (Local)**")
st.sidebar.warning("Pochi: **+254720976986**")
st.sidebar.caption("Amount: KES 15,500")

# Option 2: International (PayPal)
st.sidebar.write("🔵 **Option 2: PayPal (Global)**")
# Updated with your specific PayPal email link
paypal_url = "https://www.paypal.com/cgi-bin/webscr?cmd=_xclick&business=cyrussifa@gmail.com&amount=120.00&currency_code=USD&item_name=CompanyX_STORM_Suite_License"
st.sidebar.markdown(f"[Click here to Pay $120 via PayPal]({paypal_url})")

st.sidebar.markdown("---")
st.sidebar.write("✉️ **Support:** cyrussifa@gmail.com")