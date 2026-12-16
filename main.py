"""Write a short one-liner joke to the bounty output file."""

from pathlib import Path

# Revised: personify the jeans as a daily notification with a dreaded message,
# so the punch lands in the final quoted phrase.
LINE = (
    "I don't need a fitness tracker; my jeans send me a daily "
    "notification, and lately it's just: 'we need to talk.'"
)


def main() -> None:
    # Gate checks: UTF-8 text, 1-200 characters, exactly one line.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")

    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE, encoding="utf-8")
        except OSError:
            continue
        print(f"wrote {len(LINE)} characters to {target}: {LINE}")
        return
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
