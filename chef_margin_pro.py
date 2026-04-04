import time

def start_engine():
    # March 2026 Data: 1 USD = 129.75 KES
    rate_kes = 129.75  
    asset_price_usd = 15.50  # Dormans Premium Beans per kg
    
    print("\n" + "="*45)
    print("  KINETIC KITCHEN LEDGER: SYSTEM ACTIVE  ")
    print(f"  MARKET DATA: 1 USD = {rate_kes} KES")
    print("="*45 + "\n")
    
    try:
        while True:
            # Calculate the KES cost of the asset
            current_impact_kes = asset_price_usd * rate_kes
            timestamp = time.strftime('%H:%M:%S')
            
            print(f"[{timestamp}] ASSET: Dormans_Beans | {current_impact_kes:,.2f} KES")
            
            # This represents the 'tick' speed of the financial machine
            time.sleep(5)
            
    except KeyboardInterrupt:
        print("\n" + "="*45)
        print("  SYSTEM STANDBY: Data logged for portfolio.  ")
        print("="*45)

if __name__ == "__main__":
    start_engine()