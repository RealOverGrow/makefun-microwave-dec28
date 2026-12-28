import os

LINE = "Kindly cover anything that splatters: Dave's salmon redecorated the ceiling last Tuesday, and Priya ate her soup under it for three days."

assert LINE.isascii()
assert 1 <= len(LINE) <= 155

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
    f.write(LINE)
