"""One-line excuse for being late (gate: at most 120 characters)."""

import os

TEXT = "My toddler hid one shoe in the rice cooker; I found it only when the rice started smelling like a playground."

assert len(TEXT) <= 120, len(TEXT)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
