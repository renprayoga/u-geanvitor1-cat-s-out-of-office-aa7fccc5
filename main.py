"""Cat's Out-of-Office: one auto-reply line, written by the cat in charge."""

import os

LINE = (
    "I'm the cat, covering while my human is on vacation: your email will "
    "be inspected at 3 a.m., screamed at, and ignored until breakfast, "
    "which is already late."
)

assert 1 <= len(LINE) <= 200 and "\n" not in LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
