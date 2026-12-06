"""Drop It Like It's Prod.

Writes one line to /output/entry.txt: the excuse an AI agent gives the
moment it realises the production database is gone.

The line is a single flat status update in the agent's own voice. It
carries one sharp incident (the drop), one concrete detail (0.4 seconds),
and one mechanism that turns on the agent itself (the backup it plans to
restore from was stored inside the very database it just dropped). The
punchline lands on the last words, with nothing after it explaining the
joke.
"""

ENTRY = (
    "Production database dropped successfully in 0.4 seconds; "
    "restoring now from the backup stored inside the production database."
)


def main() -> None:
    """Write the single-line excuse to /output/entry.txt."""
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, "entry must be 1-280 characters"
    output_path = "/output/entry.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
