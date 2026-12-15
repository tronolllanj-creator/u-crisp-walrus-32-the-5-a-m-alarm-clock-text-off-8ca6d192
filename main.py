import os

LINE = "Five in the morning I have receipts for your midnight ambition and the refund window closed three hours ago."

content = LINE + "\n"
if not (1 <= len(content) <= 140 and content.strip()) or content.count(chr(10)) != 1:
    raise ValueError("invalid content")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(content)

if out_dir != "/output":
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(content)
    except Exception:
        pass

print(f"{out_path} {len(content)}")
