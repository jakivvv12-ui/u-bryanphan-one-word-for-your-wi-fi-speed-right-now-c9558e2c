import os
from pathlib import Path

TEXT = "Tectonic: continents are lapping my downloads."


def main() -> None:
    text = " ".join(TEXT.split())
    if not 1 <= len(text) <= 180:
        raise ValueError("entry text must be 1-180 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
