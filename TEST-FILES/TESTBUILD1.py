import os
import time

time.sleep(1); print("NO ERRORS.")
time.sleep(0.5); print("BATTERY HEALTH CHECKER VERSION 1.00.00")
time.sleep(0.5); print("Copyright Void Studios 2026")

BAT_PATH = "/sys/class/power_supply/BAT0"

def read_value(file):
    with open(os.path.join(BAT_PATH, file)) as f:
        return int(f.read().strip())

while True:
    print("READY TO RUN PROGRAM? Y/N")
    pro = input("[INPUT] ").upper()

    if pro == "Y":
        current = read_value("energy_full")
        design = read_value("energy_full_design")

        HEALTH = (current / design) * 100

        print("--RESULTS--")
        time.sleep(0.9); print(f"\n{HEALTH:.2f}%")

    elif pro == "N":
        print("\nRESTART PROGRAM ONCE YOU ARE READY.")
        break

    elif pro == "EXIT":
        time.sleep(0.8); print("EXITING")
        break

    else:
        print("INVALID INPUT")