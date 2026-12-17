# Residue shifts

Find the complete list of invertible multipliers that preserve an array of
integer labels indexed modulo a prime. Pure Python 3.10+, no dependencies.

```python
from residue_shifts import multipliers

print(multipliers([9, 1, 2, 2, 1]))  # [1, 4]
```

For an array of prime length p, a multiplier a must preserve every entry:
label[i] = label[(a*i) % p]. Zero is fixed. For the other positions, read
the labels in the order 1, g, g², … modulo p using a primitive root g. Now
multiplication by g acts as a cyclic shift. A prefix-function scan finds
the shortest exactly repeating block; the powers of g at multiples of
that block length give all answers. Results are ascending and exact, even
for negative or arbitrarily large labels. An invalid length raises ValueError.

The scan and output take linear time and space in p with constant-cost label
comparisons and modular multiplication. Setup costs are separate: trial division
through √p to test primality and factor p−1, then generator search by modular
exponentiation for each distinct prime divisor of p−1. Intended for in-memory
arrays, not cryptographic workloads.

Test with `python -m unittest -v`. The suite includes exhaustive binary
words up to length 12, subgroup fixtures, and a direct independent oracle.
MIT licensed.
