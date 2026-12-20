# One-line out-of-office auto-reply entry.
import os

line = "Out of office — my inbox is a museum exhibit now, and the guard went home early."
print(line)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")
