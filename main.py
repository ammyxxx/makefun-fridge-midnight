# midnight inspection, pickle compensation approved
# the light passed; dignity took the two pickles and left
import os
from pathlib import Path

cold_glow_confession = "At midnight I open the fridge to verify the light still works, then leave with two pickles as my severance package."


def raid_the_glow():
    shelf_destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    shelf_destination.mkdir(parents=True, exist_ok=True)
    with open(shelf_destination / "entry.txt", "w", encoding="utf-8") as pickle_jar:
        pickle_jar.write(cold_glow_confession)
    print(cold_glow_confession)


if __name__ == "__main__":
    raid_the_glow()
