import os

# Writes the one-line excuse to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
LINE = "Don't panic \u2014 I didn't drop the database, I just gave it early retirement and a very convincing alibi in the logs."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
