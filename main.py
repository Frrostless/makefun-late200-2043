import os

# Funniest excuse for being late, in one line.

ENTRY = """I was early, so I answered one email from my boss; it had four attachments, two questions, and a 'quick call?' that lasted until this meeting started."""

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
entry_path = os.path.join(out_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(entry_path, 0o644)
