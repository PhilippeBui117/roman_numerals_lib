"""Core conversion logic between integers and Roman numerals.

We support the standard subtractive notation used in classical Rome and
still used today.  The representation is canonical: the shortest string
that uses the seven symbols I, V, X, L, C, D, M and the six subtractive
pairs (IV, IX, XL, XC, CD, CM).  No other subtractive pairs are accepted
on input, and the output is always canonical.
"""

from __future__ import annotations

# Ordered from largest to smallest so a greedy algorithm produces the
# canonical form.  The subtractive pairs are interleaved at the correct
# position so that, for example, 4 becomes IV and not IIII.
_VALUE_SYMBOL_PAIRS: tuple[tuple[int, str], ...] = (
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
)

# The classical system has no symbol for zero and no negative numbers.
MIN_VALUE = 1
MAX_VALUE = 3999


def to_roman(num: int) -> str:
    """Convert an integer in the range 1..3999 to its canonical Roman numeral.

    Raises:
        TypeError: if *num* is not an int (bool is rejected explicitly).
        ValueError: if *num* is outside the range 1..3999.
    """
    # bool is a subclass of int, but True/False are almost certainly a bug
    # in the caller's code, so reject them rather than silently producing I.
    if isinstance(num, bool) or not isinstance(num, int):
        raise TypeError(f"expected int, got {type(num).__name__}")
    if not (MIN_VALUE <= num <= MAX_VALUE):
        raise ValueError(f"num must be between {MIN_VALUE} and {MAX_VALUE}, got {num}")

    parts: list[str] = []
    remainder = num
    for value, symbol in _VALUE_SYMBOL_PAIRS:
        while remainder >= value:
            parts.append(symbol)
            remainder -= value
    return "".join(parts)


# Valid single symbols, mapped to their values.  Used by from_roman.
_SYMBOL_VALUES: dict[str, int] = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}


def from_roman(text: str) -> int:
    """Parse a Roman numeral string and return its integer value.

    The input must use the canonical form produced by :func:`to_roman`.
    In particular, only the six classical subtractive pairs are allowed:
    IV, IX, XL, XC, CD, CM.  Strings such as ``"IIII"`` or ``"IC"`` are
    rejected even though their arithmetic value is unambiguous, because
    accepting them would make ``to_roman(from_roman(s)) != s`` for
    non-canonical inputs and blur the contract.

    Raises:
        TypeError: if *text* is not a str.
        ValueError: if *text* is empty, contains characters outside the
            seven Roman symbols, uses a non-canonical subtractive pair, or
            has a value outside 1..3999.
    """
    if not isinstance(text, str):
        raise TypeError(f"expected str, got {type(text).__name__}")
    if not text:
        raise ValueError("empty string is not a Roman numeral")

    total = 0
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch not in _SYMBOL_VALUES:
            raise ValueError(f"invalid Roman symbol {ch!r} at index {i}")

        # Check for a subtractive pair.  The pair is valid only if the
        # first symbol's value is strictly less than the second's AND the
        # pair appears in our canonical list.  This rejects both
        # non-canonical arithmetic pairs like IC and malformed pairs like
        # VX (where V > X).
        if i + 1 < n:
            nxt = text[i + 1]
            if nxt not in _SYMBOL_VALUES:
                raise ValueError(f"invalid Roman symbol {nxt!r} at index {i + 1}")
            cur_val = _SYMBOL_VALUES[ch]
            nxt_val = _SYMBOL_VALUES[nxt]
            if cur_val < nxt_val:
                # Only these six two-character strings are legal.
                pair = ch + nxt
                if pair not in _SUBTRACTIVE_PAIRS:
                    raise ValueError(
                        f"invalid subtractive pair {pair!r} at index {i}"
                    )
                total += nxt_val - cur_val
                i += 2
                continue

        total += _SYMBOL_VALUES[ch]
        i += 1

    # Round-trip check: the input must be exactly the canonical form.
    # This catches repetition errors ("IIII", "VV", "MMMM") and
    # ordering errors ("IIV", "VIV") without enumerating every rule.
    if to_roman(total) != text:
        raise ValueError(f"non-canonical Roman numeral: {text!r}")

    return total


# The six legal subtractive pairs, as a set for O(1) membership testing.
_SUBTRACTIVE_PAIRS: frozenset[str] = frozenset(
    {"IV", "IX", "XL", "XC", "CD", "CM"}
)
