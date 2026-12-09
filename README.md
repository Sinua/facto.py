# facto.py

Factoradic numbers in Python, and a fast way to jump straight to the *k*-th permutation of a list.

In the **factoradic** number system, the digit in position *i* is worth *i!*. Every integer `k` maps to exactly one permutation of `n` items, so you can go from a number to a permutation directly, without stepping through every permutation before it.

## How it works

```mermaid
flowchart LR
    K["k = 15"] -->|"divide by 2, 3, 4…<br/>keep remainders"| C["factoradic digits<br/>2 : 1 : 1"]
    C -->|"each digit = which of the<br/>remaining items to take"| P["permutation<br/>[3, 2, 4, 1]"]
    C -.->|"Σ digit × i!"| K
```

Each digit is the index of the next item to take from what's still left. To get `k = 15` from `[1, 2, 3, 4]`:

```
digits   remaining        pick index   output
  2      [1, 2, 3, 4]         2          3
  1      [1, 2, 4]            1          2
  1      [1, 4]               1          4
  –      [1]                  0          1      →  [3, 2, 4, 1]
```

The naive way removes each item from a Python list, which costs O(n) per pick and **O(n²)** in total. facto.py keeps the remaining items in a **segment tree** where each leaf is 1 if its item is still available. "Find the *d*-th remaining item" becomes a single walk down the tree, and that item's leaf is then set to 0. Each pick costs O(log n), so a full permutation costs **O(n log n)**.

```mermaid
flowchart TD
    R["4 left"] --> A["2"]
    R --> B["2"]
    A --> a1["1 · item 1"]
    A --> a2["1 · item 2"]
    B --> b1["1 · item 3"]
    B --> b2["1 · item 4"]
```

*Looking for the 3rd remaining item (digit 2): the left subtree has 2, so go right with 3 − 2 = 1, which lands on item 3. Mark it 0 and update the counts on the way back up.*

## Usage

```python
from facto import (
    Facto, decimal_to_coefficients, coefficients_to_decimal,
    permutation_from_coefficients, next_permutation,
)

decimal_to_coefficients(15)        # [2, 1, 1]
coefficients_to_decimal([2, 1, 1]) # 15
Facto(15)                          # Facto(15), prints as 2:1:1
Facto(3) + Facto(4)                # Facto(7)

permutation_from_coefficients([1, 2, 3, 4], [2, 1, 1])  # [3, 2, 4, 1]
next_permutation([1, 2, 3, 4])                          # [1, 2, 4, 3]  (classic O(n) step, in place)
```

Digits are written most significant first. The final `0!` digit is always 0, so it is left out. Permutations are numbered in the same order as `itertools.permutations`, which is lexicographic order when the input is sorted.

## Development

```bash
pip install -e ".[dev]" && pytest         # tests, checked against itertools
pip install -e ".[bench]" && python benchmark.py   # jump to k vs. step k times, plotted
```
