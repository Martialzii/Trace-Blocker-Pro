import time
import os
import subprocess

def run_sentinel():
    target_apps = ["notepad.exe", "snippingtool.exe", "taskmgr.exe"]
    print(f"🚀 SENTINEL ACTIVE | PID: {os.getpid()}")
    
    while True:
        try:
            # 1. Scan system
            output = subprocess.check_output('tasklist', shell=True).decode()
            
            for app in target_apps:
                if app.lower() in output.lower():
                    with open("trace_log.txt", "a") as f:
                        f.write(f"[{time.ctime()}] DETECTED: {app}\n")
            
            # 2. Auto-Scrub logs (>10KB)
            if os.path.exists("trace_log.txt"):
                if os.path.getsize("trace_log.txt") > 10240:
                    os.remove("trace_log.txt")
            
            time.sleep(10)

        except Exception as e:
            with open("crash_log.txt", "a") as f:
                f.write(f"[{time.ctime()}] ERROR: {str(e)}\n")
            time.sleep(10)

if __name__ == "__main__":
    run_sentinel()