# GeoEnclosure 0.3.2: common mistakes (read before writing code)

Short list of calls that do NOT work, with the call that does. Everything here follows API.md.

## 1. Rationals only, never float

`i/40` in Python is a float. Box, interval and point reject float, bool and decimal strings.

```python
from fractions import Fraction
cell = box.Box([(Fraction(i, 40), Fraction(i + 1, 40)), (Fraction(j, 8), Fraction(j + 1, 8))], backend="stdlib")
# also accepted: int, or a reduced rational string such as "1/40"
```

The error for a float is `TypeError: rational: expected str` (it means: expected Fraction, int or rational string).

## 2. Interval arithmetic

Operators: `+ - * /`, unary `-`, `abs`. Both operands must be Interval. There is no `**`.

```python
from geoenclosure import enclose as en
two = en.point(2)          # constants become intervals
x2 = en.sq(x)              # x**2
x3 = x2 * x                # x**3
y = x3 - two * x2          # not 2*x2, not x**3
lo, hi = y.bounds()        # exact endpoints
```

Division raises ZeroDivisionError if the divisor contains 0.

## 3. Parameters over the whole cell, not the midpoint

```python
w, g = en.from_box(tile)   # intervals in axis order, cover the whole tile
```

A decision must hold for every point of the tile. `tile.midpoint()` gives one point only.

## 4. Names that do not exist

| Wrong | Use instead |
|---|---|
| `en.roots(...)` | There is no 1-D root finder. See section 5. |
| `en.axis(0)` | `["axis", 0]` exists only inside ledger probes (data, not Python). |
| `en.div(a, b)`, `en.pow` | `a / b`, `en.sq`, products |
| `isinstance(d, cover.DECIDED)`, `d.label` | DECIDED is a function. Keep your own dict of results. |
| `header._replace(...)` | Build a new `ledger.Header(...)`. |

## 5. Counting roots of p(x) on [a, b] with interval parameters

Write p as a Python function of Interval arguments. Cut [a, b] into pieces with rational ends.

```python
from geoenclosure import read
def sgn(v): return read.sign(v)          # POS, NEG, EXACT_ZERO, CONTAINS_ZERO
s = sgn(p(en.interval(a1, b1), w, g))
```

- POS or NEG on a whole piece: no root there.
- p' POS or NEG on the piece, and the signs of p at the two ends (use `en.point(a1)`, `en.point(b1)`) are opposite and strict: exactly one simple root.
- Otherwise: cut the piece further; stop at a registered depth and return `cover.UNDECIDED("SIGN")` (or another listed code).

Sum over pieces. For a large x bound X, show the leading term wins on [X, infinity) by algebra and register it.

## 6. classify and cover.run

```python
from geoenclosure import cover, ledger
results = {}
def classify(tile):
    w, g = en.from_box(tile)
    ...                                   # decide using intervals only
    results[tile.bounds] = (h, p_u, p_s, a, m_plus, m_minus)
    return cover.DECIDED(f"h={h},p_u={p_u},p_s={p_s},a={a},m_plus={m_plus},m_minus={m_minus}")
summary = cover.run(header, classify, out=new_empty_dir)
```

Return exactly one of: `cover.DECIDED(label)`, `cover.NO_SOLUTION`, `cover.SPLIT(axis)`, `cover.EXCLUDED("X_...")` (registered), `cover.UNDECIDED(code)` with code in BOUNDARY, SINGULARITY, SIGN, KRAWCZYK, OVERLAP, DEPTH, INNER_LIMIT, INCOMPLETE. Raise an exception only for a real error (e.g. a failed identity check).

For the trial, give each trial cell its own Header with that cell as `domain` (one cover.run per cell, each into a new empty folder).

## 7. When you get a traceback

Read the last line of your own file in the traceback. Change that line. Returning the same file again will fail the same way.
