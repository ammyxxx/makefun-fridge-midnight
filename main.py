import os

LINE = 'At midnight I open the fridge to verify the light still works, then leave with two pickles as my severance package.'

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE)
print(LINE)
