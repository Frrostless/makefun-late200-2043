import os

# Funniest excuse for being late, in one line.

ENTRY = """My neighbour knocked at 8:15 holding a flat-pack wardrobe and a screwdriver, saying 'two minutes'; at 8:47 I was holding the wardrobe, the screwdriver, and his marriage together."""

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
entry_path = os.path.join(out_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(entry_path, 0o644)
