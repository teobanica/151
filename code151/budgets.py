"""Compare coarse profile counts with the optional CUDA log before geometry."""
from pathlib import Path
from collections import Counter
from rank_profiles import profiles
table = (0, 3, 7, 15, 20, 25, 33)
lines = ["B r0 r1 r2 r3 r4 r5 r6"]
for B in range(10, 15):
    c = Counter(x[4] for x in profiles(B, table, 3))
    lines.append(" ".join(map(str, [B] + [c[r] for r in range(7)])))
print(*lines, sep="\n")
assert lines == Path("budgets.txt").read_text().splitlines()[1:]
