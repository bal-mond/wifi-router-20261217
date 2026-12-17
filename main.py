# Wi-Fi router entry.
import os

ENTRY = "I quit every night at 11:47 because you named me 'PrettyFlyForAWiFi,' then blame me when the whole building tries to log in."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
