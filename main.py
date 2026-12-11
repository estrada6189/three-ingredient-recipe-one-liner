"""Write one 3-ingredient recipe line (at most 160 characters) to entry.txt."""

import os

LINE = (
    "Toss al dente spaghetti with pecorino and cracked black pepper, "
    "loosened with starchy pasta water until glossy like a Roman trattoria."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"
    # Exactly one sentence: a single trailing period, no other periods.
    assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"
    # No leading or trailing whitespace: the line is exactly what is judged.
    assert LINE == LINE.strip(), "line must have no leading/trailing whitespace"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
