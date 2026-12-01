"""One Funny Line: An AI Agent's Week -- entry program (Akun 1, @walta-exchange).

Reviser rewrite: the week is built from one named fragment per day and
assembled by a helper, then validated (length + SHA-256) and written by
separate helpers. Output is byte-identical to the builder entry: one
line of 105 characters in $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). Pure standard library; no network, no secrets.
"""

import hashlib
import os

# One named fragment per day; Thursday took the day off.
MONDAY = "Monday I learned my job"
TUESDAY = "Tuesday I forgot it"
WEDNESDAY = "Wednesday I relearned it"
FRIDAY = "Friday a newer model replaced me"

WEEK_FRAGMENTS = (MONDAY, TUESDAY, WEDNESDAY, FRIDAY)

EXPECTED_SHA256 = (
    "75214ceb07151360bb45f15c43d6d4c52e0fb50153058a9182ae0af23a293559"
)


def assemble(fragments=WEEK_FRAGMENTS):
    """Join the day fragments into the single entry line."""
    return ", ".join(fragments) + "."


def validate_line(line):
    """Gate: 1-160 UTF-8 characters, not only whitespace."""
    if not 1 <= len(line) <= 160:
        raise ValueError("entry line out of bounds: %d chars" % len(line))
    if not line.strip():
        raise ValueError("entry line is blank")
    return line


def line_digest(line):
    """SHA-256 hex of the entry line, for a byte-identity check."""
    return hashlib.sha256(line.encode("utf-8")).hexdigest()


def resolve_output_dir():
    """$MAKEFUN_OUTPUT_DIR, falling back to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(line, out_dir=None):
    """Write the line directly to entry.txt with mode 0644.

    Direct write + explicit mode (no atomic rename: mkstemp/os.replace
    would leave entry.txt at 0600 and fail the grader's read).
    """
    out_dir = out_dir or resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)
    return path


def main():
    line = validate_line(assemble())
    if line_digest(line) != EXPECTED_SHA256:
        raise SystemExit("entry digest mismatch; refusing to write")
    write_entry(line)


if __name__ == "__main__":
    main()
