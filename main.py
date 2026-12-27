"""Write the one-line password excuse to entry.txt."""
import os

ENTRY = "Third lockout this month \u2014 I whispered the new password to my houseplant for safekeeping, and Gerald took it to the grave."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
