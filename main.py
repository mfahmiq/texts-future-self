"""Texts From Your Future Self — make.fun entry.

Writes one funny text message from the writer's future self to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it to stdout.

The entry is a fixed string; the program's only job is to deliver it
byte-identically. No network, no file reads, no secrets.
"""

ENTRY = (
    "It's me, you in 10 years. Good news: you finally finish the novel. "
    "Bad news: it's 40,000 words about your landlord and nobody will "
    "publish it."
)


def main() -> None:
    import os
    from pathlib import Path

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
