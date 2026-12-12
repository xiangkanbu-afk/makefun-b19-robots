import os

TEXT = "My kettle now gives me life advice, my vacuum has opinions about my furniture, and my commute drives itself — I used to run the house, now I'm just the guest who pays the Wi-Fi."

out_dir = os.environ.get("OUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
