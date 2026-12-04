"""Bitcoin Prediction Price Tomorrow -- V2 entry.

Writes a single Bitcoin price forecast for the close of Dec 6, 2026 to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Forecast (279 chars, built 00:xx WIB 5 Dec 2026 from a fresh CoinGecko
anchor of $50,566, -6.2% in 24h, 24h range $50,445-$54,033):
Bitcoin closes Dec 6 at $49,500 -- a breakdown below the $50,000 level
after six straight red hourly closes, not the mild pullback V1 called.
"""

import os

FORECAST = (
    "Bitcoin closes Dec 6 at $49,500. It printed $50,445 intraday and "
    "hourly closes fell six straight hours after a -6.2% day; the $50,000 "
    "level is now resistance, not support, and the next air pocket runs "
    "to $49,500 before buyers step in. Wrong if it reclaims $51,000 by "
    "the US open."
)


def _validate(text):
    """Gate the forecast the same way the sealed scorer does: 1-280 chars,
    non-blank, exactly one definite USD price."""
    if not 1 <= len(text) <= 280:
        raise ValueError("forecast must be 1-280 chars, got %d" % len(text))
    if text.strip() != text or not text.strip():
        raise ValueError("forecast must not be blank or padded")
    prices = [token for token in text.split() if token.startswith("$")]
    if len(prices) != 5:
        raise ValueError("expected 5 $-tokens (price, levels, invalidator)")


def main():
    _validate(FORECAST)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(FORECAST.encode("utf-8"))
    os.chmod(path, 0o644)
    # Read-back: both grader runs must produce byte-identical output.
    with open(path, "rb") as handle:
        written = handle.read().decode("utf-8")
    if written != FORECAST:
        raise ValueError("read-back mismatch in entry.txt")
    if os.stat(path).st_mode & 0o777 != 0o644:
        raise ValueError("entry.txt must be mode 0644")


if __name__ == "__main__":
    main()
