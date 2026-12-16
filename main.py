"""Write the 2 AM three-ingredient snack recipe entry.

The entry is a single plain-text recipe of 1-600 characters using exactly
three ingredients. It is written fresh on every run to /output/entry.txt,
falling back to output/entry.txt when /output is not writable.
"""

from pathlib import Path

ENTRY = """Crisp Cheese-Lace Fold - 4 minutes, one pan

Ingredients (exactly 3): 1 large flour tortilla; 1/2 cup shredded sharp cheddar; 1 tsp hot sauce.

Heat a dry nonstick skillet over medium-high. Scatter half the cheddar in a circle wider than the tortilla, lay the tortilla on top, and press. Scatter the rest of the cheddar over it and dot with hot sauce. After about 90 seconds, when the cheese underneath turns deep gold and lacy, fold in half and press 30 seconds per side.

Eat over the sink, no plate: shattering salty cheese lace outside, molten cheddar and a hot, tangy bite inside.
"""


MAX_ENTRY_CHARS = 600
TARGETS = (Path("/output/entry.txt"), Path("output/entry.txt"))


def validate_entry(text: str) -> str:
    """Return the stripped entry, rejecting blank or oversized text."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be only white space")
    if len(cleaned) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_ENTRY_CHARS} characters, got {len(cleaned)}"
        )
    return cleaned


def write_entry(text: str) -> Path:
    """Write the entry to the first writable target and return that path."""
    errors: list[str] = []
    for target in TARGETS:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            target.chmod(0o644)
        except OSError as exc:
            errors.append(f"{target}: {exc}")
            continue
        return target
    raise SystemExit(
        "could not write entry.txt to /output or output/ (" + "; ".join(errors) + ")"
    )


def main() -> None:
    text = validate_entry(ENTRY)
    target = write_entry(text)
    print(f"wrote {target} ({len(text)} characters)")


if __name__ == "__main__":
    main()
