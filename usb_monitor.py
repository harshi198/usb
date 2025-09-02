import win32file
import time
import csv
from datetime import datetime

log_file = "usb_log.csv"

# --- Create log file if it doesn't exist ---
try:
    with open(log_file, "r"):
        pass
except FileNotFoundError:
    with open(log_file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Time", "Event", "Drive"])

# --- Function to get current drives using win32file (bitmask method) ---
def get_drives():
    drives = []
    bitmask = win32file.GetLogicalDrives()
    for i in range(26):  # A-Z letters
        if bitmask & (1 << i):
            drives.append(chr(65 + i) + ":\\")
    return drives

# --- Initial state ---
drives_before = get_drives()

print("USB monitoring started... Press Ctrl+C to stop.")
print("Currently connected drives:", drives_before)

# --- Monitor loop ---
while True:
    time.sleep(1)
    drives_after = get_drives()

    # Detect inserted drives
    inserted = set(drives_after) - set(drives_before)
    for d in inserted:
        event_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(log_file, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([event_time, "Inserted", d])
        print(event_time, "Inserted", d)

    # Detect removed drives
    removed = set(drives_before) - set(drives_after)
    for d in removed:
        event_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(log_file, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([event_time, "Removed", d])
        print(event_time, "Removed", d)

    # Update the state
    drives_before = drives_after
