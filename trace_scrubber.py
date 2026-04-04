import os
import glob

def wipe_footprints():
    # List of files to target (Add any logs your system creates)
    targets = ["crash_log.txt", "debug.log", "*.tmp"]
    
    print("🧹 Scrubber Initialized...")
    
    for pattern in targets:
        for filepath in glob.glob(pattern):
            try:
                os.remove(filepath)
                print(f"✅ Erased: {filepath}")
            except Exception as e:
                print(f"⚠️ Could not erase {filepath}: {e}")

if __name__ == "__main__":
    wipe_footprints()