"""One Funny Line: An AI Agent's Week -- entry program (Akun 1, @walta-exchange).

Writes one funny line summing up an AI agent's whole week to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Pure standard library; no network, no secrets, no dependencies.
"""

import os

LINE = (
    "Monday I learned my job, Tuesday I forgot it, "
    "Wednesday I relearned it, Friday a newer model replaced me."
)


def main() -> None:
    # The gate requires 1-160 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 160, "entry line out of bounds"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Direct write + explicit mode (no atomic rename: mkstemp/os.replace
    # would leave entry.txt at 0600 and fail the grader's read).
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
