"""One-line Wi-Fi excuse, in the router's own voice.

Writes exactly one English line to /output/entry.txt.
The line: a specific human cost (a job interview cut at the hiring
sentence), a router-true count (47 devices), and a concrete object
doing the impossible (the fridge claiming the last bar of signal).
"""

LINE = (
    "I dropped your job interview at \"we'd like to hire you\" "
    "— 47 devices were screaming at me, and the fridge had "
    "claimed your last bar to report the milk was dying."
)

MAX_CHARS = 200


def guard(line: str) -> str:
    """Enforce the sealed gate: UTF-8, 1-200 chars, one line, real text."""
    assert isinstance(line, str), "entry must be text"
    assert 1 <= len(line) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line.strip(), "entry must not be only whitespace"
    line.encode("utf-8")  # raises if not encodable
    return line


def main() -> None:
    import os

    text = guard(LINE)
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file is exactly the one line.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
