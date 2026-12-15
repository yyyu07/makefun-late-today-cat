import os

TEXT = "My cat sat on my only shoes like a tiny landlord collecting rent, so I negotiated my release in one sock, paying in tuna."

assert 1 <= len(TEXT) <= 200, f"length {len(TEXT)} out of range 1-200"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)

print(TEXT)
