import time
import json

class StormIncomeAgent:
    def __init__(self, rate_per_kg=0.50): # 0.50 KES per kg processed
        self.rate = rate_per_kg
        self.unbilled_kg = 0.0
        self.total_revenue_generated = 0.0

    def process_entry(self, weight_delta):
        """Calculates real-time earnings based on production flow."""
        self.unbilled_kg += weight_delta
        earnings = weight_delta * self.rate
        self.total_revenue_generated += earnings
        
        # AGENTIC DECISION: If unbilled amount exceeds 100 KES, trigger billing
        if (self.unbilled_kg * self.rate) >= 100.0:
            self.trigger_mpesa_stk_push()
            self.unbilled_kg = 0 # Reset after billing
            
        return earnings

    def trigger_mpesa_stk_push(self):
        """Placeholder for your Daraja API integration."""
        print(" [AGENT] Threshold Reached! Sending M-Pesa STK Push to Manager...")
        # logic: requests.post(MPESA_URL, data=payload)
