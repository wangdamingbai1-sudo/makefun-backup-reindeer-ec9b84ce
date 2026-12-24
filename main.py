# Naming Santa's backup reindeer in one breath.
import os

LINE = (
    "Meet Sleetnik: Santa's backup reindeer, hired for emergencies, "
    "fired every year for eating the emergency carrots."
)

if __name__ == "__main__":
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
