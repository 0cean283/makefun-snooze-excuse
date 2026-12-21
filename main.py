import os

# One sentence to the alarm, asking for five more minutes (gate: 1-200 chars).
LINE = "Five more minutes, please: my pillow has filed for custody, and I can't leave bed until the hearing ends."
assert 1 <= len(LINE) <= 200, "line outside the 1-200 character gate"

def write_entry():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

if __name__ == "__main__":
    write_entry()
