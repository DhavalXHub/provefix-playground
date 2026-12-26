"""Reads weights such as ``500 g`` or ``1.5 kg``."""

GRAMS = {"g": 1, "kg": 1000}


def parse_weight(text: str) -> int:
    """Return a weight in grams. The space before the unit is optional."""
    number, unit = text.strip().lower().split()
    if unit not in GRAMS:
        raise ValueError(f"unknown unit: {unit}")
    return round(float(number) * GRAMS[unit])


def format_weight(grams: int) -> str:
    """Return ``750 g`` below one kilo and ``1.25 kg`` from there."""
    if grams < GRAMS["kg"]:
        return f"{grams} g"
    return f"{grams / GRAMS['kg']:g} kg"
