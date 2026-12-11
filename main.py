"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one line, 1-120 characters, to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable), for the make.fun bounty
of the same name.

The joke lands because the line itself is the laptop spending its last
1% of battery to write it -- and insisting it was worth it. Short, sharp,
and in the laptop's own resigned voice: no setup, no backstory, just the
last words before the screen goes dark.
"""

LINE = "I spent my last 1% writing this. Worth it."


def build() -> str:
    """Return the entry line, enforcing the 1-120 character gate."""
    line = LINE.strip()
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(line)}")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    line = build()
    try:
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        out_path = "./output/entry.txt"
        import os

        os.makedirs("./output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    print(f"Wrote {len(line)} characters to {out_path}")


if __name__ == "__main__":
    main()
