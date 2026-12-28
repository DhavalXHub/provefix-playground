"""Text for printed labels."""

ELLIPSIS = "..."


def shorten(text: str, width: int) -> str:
    """Fit text into ``width`` characters. Longer text ends with three dots."""
    if width < len(ELLIPSIS):
        raise ValueError("width is too small")
    if len(text) <= width:
        return text
    # Truncate to width minus the ellipsis length, then add ellipsis
    truncated = text[:width - len(ELLIPSIS)].rstrip()
    return truncated + ELLIPSIS


def address_block(name: str, street: str, city: str, country: str = "") -> str:
    """Return the address, one part per line."""
    return "\n".join([name, street, city, country.upper()]).strip()
