"""Reproduce the finite examples for Commuting families of Hadamard matrices 3."""
from difflib import unified_diff
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent
CASES = ("row_cuts", "minimal_cases", "row_cases", "check25", "order36", "rank_profiles", "equality36", "bounds25")


def main():
    if sys.version_info < (3, 10) or not __debug__:
        raise SystemExit("Use Python 3.10+ without -O or PYTHONOPTIMIZE.")
    for stem in CASES:
        ref = HERE / ("checks25.txt" if stem == "check25" else stem + ".txt")
        expected = ref.read_text(encoding="utf-8")
        actual = subprocess.check_output(
            [sys.executable, "-B", stem + ".py"], cwd=HERE, text=True
        )
        if actual != expected:
            difference = unified_diff(
                expected.splitlines(keepends=True), actual.splitlines(keepends=True),
                fromfile=ref.name, tofile=stem + ".py output"
            )
            raise SystemExit("".join(difference))
        print(f"PASS {stem}.py", flush=True)
    for stem in ("budgets","profile_grid","escape36"):
        subprocess.run([sys.executable, "-B", stem + ".py"], cwd=HERE, check=True,
                       stdout=subprocess.DEVNULL)
        print(f"PASS {stem}.py", flush=True)
    print("All CPU checks passed, including the archived CUDA comparisons.")


if __name__ == "__main__":
    main()
