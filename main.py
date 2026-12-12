import os

# Funniest excuse for being late, in one line.

ENTRY = """A delivery rider handed me a parcel for flat 12, flat 12 handed me one for flat 9, and I became the building's unpaid postal service for three floors and one very grateful cat."""

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
entry_path = os.path.join(out_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(entry_path, 0o644)
