"""Your Wallet the Day After Payday: One Honest Line.

The wallet speaks for itself, one day after payday, and names the exact
purchases that emptied it.
"""

from pathlib import Path

LINE = (
    "Yesterday you spent $64 on a fern, $41 on its pot, and $28 on a lamp "
    "so it could photosynthesize; today I'm empty, and the fern is living "
    "rent-free under its own sun."
)


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) <= 200, len(LINE)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
