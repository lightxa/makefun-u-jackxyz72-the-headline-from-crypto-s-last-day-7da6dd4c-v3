"""The Headline From Crypto's Last Day (variant 3).

Writes a single newspaper headline to /output/entry.txt.

Angle: a weather forecast bulletin. The obituary angle (variant 1)
and the death declaration angle (variant 2) are already taken, so this
variant reports crypto's last day the way a newspaper reports the
weather: losses and regret as the forecast, with no recovery expected.
"""

from pathlib import Path

HEADLINE = "CRYPTO FORECAST: HEAVY LOSSES, SCATTERED REGRET, NO RECOVERY EXPECTED"

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the competition gate: 1-200 chars, one line, not blank."""
    if not isinstance(text, str):
        raise TypeError("headline must be a string")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            f"headline must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("headline must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("headline must be a single line")


def main() -> None:
    """Validate the headline, then write it to /output/entry.txt."""
    validate(HEADLINE)
    out_path = Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(HEADLINE, encoding="utf-8")
    print(f"wrote {len(HEADLINE)} characters to {out_path}")


if __name__ == "__main__":
    main()
