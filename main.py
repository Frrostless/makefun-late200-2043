import os

# Funniest excuse for being late, in one line.

ENTRY = """I was on time until my sister rang from the airport to say she'd landed early, needed picking up, and had told Mum I had already agreed — Mum was on speaker, so I drove."""

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
entry_path = os.path.join(out_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(entry_path, 0o644)
