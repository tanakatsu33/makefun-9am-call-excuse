"""make.fun bounty entry: Missed the 9 AM Call? Best One-Line Excuse Wins."""
from pathlib import Path

EXCUSE = (
    "At 8:58 I got a reference call for my old boss. They asked about weaknesses. "
    "I started chronologically."
)


def main() -> None:
    assert len(EXCUSE) <= 120 and "\n" not in EXCUSE
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
