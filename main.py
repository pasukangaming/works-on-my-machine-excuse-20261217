"""Write the one-line excuse for this make.fun entry.

The competition gate reads UTF-8 text from /output/entry.txt and accepts
1 to 280 characters. This program therefore does one deliberately small
job: it stores a single confession, with no setup instructions hiding
behind it and no second line sneaking in through the back door.
"""

from pathlib import Path


EXCUSE = (
    "My README says 'works on my machine' because my machine is the "
    "imaginary one where the dependencies are installed, the .env is "
    "committed, and I actually ran the tests I described."
)


def output_path() -> Path:
    """Return the grader's output path, creating its folder if needed.

    A local run on a machine without a writable /output falls back to a
    sibling output folder, so the same check can be repeated by hand
    without changing the line the grader receives.
    """
    folder = Path("/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError:
        folder = Path(__file__).resolve().parent / "output"
        folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    """Validate the line, then write it as the complete entry."""
    line = " ".join(EXCUSE.split())
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on one line")
    output_path().write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
