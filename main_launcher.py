import os
import sys
import subprocess

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def run_script(script_name):
    print(f"\n[>] Launching {script_name}...")
    try:
        # Use 'py' or 'python' depending on your path setup
        subprocess.run([sys.executable, script_name], check=True)
    except Exception as e:
        print(f"[!] Error running {script_name}: {e}")
    input("\nPress Enter to return to Menu...")

def main_menu():
    while True:
        clear_screen()
        print("""
==================================================
        MARTIALZII COMMAND CENTER v1.0
   [ Private Limited Co. Development Suite ]
==================================================
1.  TRACE BLOCKER PRO (Core Engine)
2.  SECURITY AUDIT (Port Watcher)
3.  DEVICE IDENTITY (HWID Locker)
4.  STEALTH VAULT (Encryption Tool)
5.  KITCHEN FLOW (Catering Margin Pro)
--------------------------------------------------
0.  EXIT SYSTEM
==================================================
        """)
        
        choice = input("Select an Asset to Initialize: ").strip()

        if choice == '1':
            target = input("Enter filename to anonymize: ")
            subprocess.run([sys.executable, "tb_core_engine.py", target])
            input("\nProcess Complete. Press Enter...")
        elif choice == '2':
            run_script("port_watcher.py")
        elif choice == '3':
            run_script("hw_locker.py")
        elif choice == '4':
            run_script("vault_stealth.py")
        elif choice == '5':
            run_script("chef_margin_pro.py")
        elif choice == '0':
            print("Shutting down Martialzii Command Center. Goodbye, Cyrus.")
            break
        else:
            print("Invalid Selection. Try again.")
            os.system("timeout 2 > nul")

if __name__ == "__main__":
    main_menu()