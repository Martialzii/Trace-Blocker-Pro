import time, csv, os
from datetime import datetime

# CONFIG
LIMIT, FILE, DATA = 2000.0, "bean_history.csv", []

def get_stats():
    if not DATA: return 0, 0
    return max(DATA), min(DATA)

print("--- MARTIALZII BI: DORMANS_BEANS TRACKER ---")

try:
    while True:
        # 1. DATA INPUT (Simulated for Dormans_Beans)
        val, ts = 2011.12, datetime.now().strftime("%H:%M:%S")
        DATA.append(val)
        
        # 2. LOGIC: AVG, HIGH, LOW
        avg = sum(DATA[-5:]) / len(DATA[-5:])
        high, low = get_stats()
        
        # 3. PERSISTENCE (CSV)
        with open(FILE, "a", newline="") as f:
            csv.writer(f).writerow([ts, val, avg, high, low])
            
        # 4. THE BOTH MOVE: VISUALIZER + ALERT
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"--- LIVE MARKET FEED | {ts} ---")
        print(f"CURRENT: {val} KES")
        print(f"SESSION HIGH: {high} | SESSION LOW: {low}")
        print(f"TREND (AVG): {avg:.2f}")
        
        if val < LIMIT:
            print(f"\n[!!!] ALERT: PRICE BELOW {LIMIT} KES [!!!]")
            # Potential sound trigger here later
            
        print("\n(Ctrl+C to exit and save to Ledger)")
        time.sleep(5)

except KeyboardInterrupt:
    print(f"\n[!] Session Closed. Audit trail saved to {FILE}")