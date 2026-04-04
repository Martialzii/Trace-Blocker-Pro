import os, sys, subprocess

def clear(): os.system('cls' if os.name == 'nt' else 'clear')

def run_script(name):
    print(f"\n[>] Launching {name}...")
    try:
        subprocess.run([sys.executable, name], check=True)
    except Exception as e:
        print(f"[!] Error: {e}")
    input("\nPress Enter to return...")

def main():
    while True:
        clear()
        print("==========================================")
        print("      MARTIALZII COMMAND CENTER v1.1      ")
        print("==========================================")
        print("1. TRACE SCRUBBER (Privacy)")
        print("2. STEALTH ENGINE (Security)")
        print("5. KITCHEN MARGINS (Catering)")
        print("7. SYSTEM SHIELD (Hardener)")
        print("8. MARKET TRACKER (Jangol BI)")
        print("9. STORM DEPLOY (Release Manager)")
        print("0. EXIT SYSTEM")
        print("==========================================")
        
        choice = input("Select Asset: ")
        if choice == '1': run_script("trace_scrubber.py")
        elif choice == '2': run_script("stealth_engine.py")
        elif choice == '5': run_script("chef_margin_pro.py")
        elif choice == '7': run_script("sys_hardener.py")
        elif choice == '8': run_script("jangol_tracker_pro.py")
        elif choice == '9': run_script("STORM_DEPLOY.py")
        elif choice == '0': break

if __name__ == "__main__":
    main()