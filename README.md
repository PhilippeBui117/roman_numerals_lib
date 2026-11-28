# roman_numerals_lib

Convert between integers and Roman numerals, both directions, with a
canonical representation.

```python
from roman_numerals_lib import to_roman, from_roman

to_roman(1987)      # 'MCMLXXXVII'
from_roman('MMXXIV')  # 2024
```

## Why this exists

Most one-liner Roman numeral converters accept any string that adds up to
the right number, so `from_roman('IIII')` returns 4 and
`from_roman('IC')` returns 99.  That is convenient but it means the
function has no single inverse: `to_roman(from_roman('IIII'))` returns
`'IV'`, not `'IIII'`.  This library makes the opposite trade-off.  It
defines one canonical form — the shortest string using the classical
subtractive pairs — and rejects everything else.  The contract is then
simple and testable: `to_roman(from_roman(s)) == s` for every accepted
`s`, and `from_roman(to_roman(n)) == n` for every `n` in range.

The cost is that historical or decorative variants (`IIII` on a clock
face, `IC` in some medieval texts) are not accepted.  If you need to
parse those, this is not the library for you.

## API

- `to_roman(num: int) -> str` — convert an integer in `1..3999` to its
  canonical Roman numeral.  Raises `TypeError` for non-integers (including
  `bool`) and `ValueError` outside the range.
- `from_roman(text: str) -> int` — parse a canonical Roman numeral.
  Raises `TypeError` for non-strings and `ValueError` for empty input,
  invalid symbols, non-canonical subtractive pairs, or any string that is
  not the canonical form of its own value.

## The awkward edge

`from_roman` is deliberately stricter than arithmetic alone requires.
`from_roman('IIII')` raises `ValueError`, not `4`.  The check is a
round-trip: after summing the symbols we re-encode the total and compare
it to the input.  That single comparison catches repetition errors
(`IIII`, `VV`, `MMMM`), ordering errors (`IIV`, `VIV`), and illegal
subtractive pairs (`IC`, `IM`, `VX`) without a long list of hand-written
rules.  It also means the error message is about canonicity rather than
about which specific rule was broken.

## Range

The classical system has no symbol for zero and no standard symbol above
3999, so the accepted range is `1..3999` in both directions.
