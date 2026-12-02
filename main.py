# Funniest One-Line Programmer Horoscope
# Writes a single horoscope line to $MAKEFUN_OUTPUT_DIR/entry.txt
# (the harness mounts that directory as /output). Stdlib only, no
# network, no randomness: the output is fully deterministic.

import os

HOROSCOPE = (
    "Jupiter squares your sprint board this week: the ticket marked "
    "'quick win' will outlive two managers and one rebrand."
)


def main():
    # Gate check, mirroring the sealed scorer: 1-159 characters,
    # not only whitespace. Fail loudly rather than ship an invalid entry.
    if not (1 <= len(HOROSCOPE) <= 159) or not HOROSCOPE.strip():
        raise SystemExit("horoscope fails gate: length %d" % len(HOROSCOPE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline: the file content
    # is the entry, character for character.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(HOROSCOPE)
    print(HOROSCOPE)


if __name__ == "__main__":
    main()

