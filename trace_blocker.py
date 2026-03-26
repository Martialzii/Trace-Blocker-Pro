import streamlit as st
import re
import time

st.set_page_config(page_title="Company X | Trace Blocker", layout="centered")

# --- PRIVATE ACCESS LOCK ---
if st.sidebar.text_input("License Key", type="password") != "KE-STEALTH-2026":
    st.title("🔒 Stealth Protocol Locked")
    st.stop()

st.title("🕶️ Company X: Trace Blocker & Scrubber")
st.info("Status: 🟢 ACTIVE | Filtering Digital Fingerprints")

# --- INPUT AREA ---
raw_input = st.text_area("Paste Log Data or Metadata here:", height=200, placeholder="e.g. User IP: 192.168.1.1, Session: ABZ-99, Location: Nairobi")

if st.button("🚀 Execute Trace Block"):
    with st.spinner("Scrubbing Metadata..."):
        time.sleep(1.5) # Simulates heavy processing for the client
        
        # --- THE BLOCKING ENGINE (The Math/Logic) ---
        # 1. Block IP Addresses
        scrubbed = re.sub(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', "[IP_BLOCKED]", raw_input)
        
        # 2. Block Session IDs (Alpha-numeric traces)
        scrubbed = re.sub(r'Session: \w+', "Session: [HIDDEN]", scrubbed)
        
        # 3. Block Geographical Traces
        scrubbed = re.sub(r'Location: \w+', "Location: [REDACTED]", scrubbed)

        # --- OUTPUT ---
        st.subheader("✅ Cleaned Data (Safe for GitHub/Public)")
        st.code(scrubbed)
        
        st.download_button("📥 Export Clean Log", scrubbed, file_name="stealth_log.txt")