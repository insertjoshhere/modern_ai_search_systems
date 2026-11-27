"""Lab 2.2 checker.

Runs a candidate `ebr.py` (the starter you edited, by default) and verifies the
two findings hold *directionally*. It does not require exact numbers — only that
the relationships the lab is teaching come out the right way, so it stays robust
across machines.

Usage:
    python run_lab.py                 # checks ./starter/ebr.py
    python run_lab.py reference       # checks ./reference/ebr.py (should pass)
    python run_lab.py path/to/ebr.py  # checks an explicit file
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def resolve_target(arg: str | None) -> Path:
    if arg is None:
        return HERE / "starter" / "ebr.py"
    if arg in ("starter", "reference"):
        return HERE / arg / "ebr.py"
    return Path(arg).resolve()


def run(target: Path) -> str:
    proc = subprocess.run(
        [sys.executable, target.name],
        cwd=target.parent,
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        print(proc.stdout)
        print(proc.stderr, file=sys.stderr)
        raise SystemExit(
            f"\nFAIL: {target} exited with code {proc.returncode}. "
            "Have you completed all four TODOs?"
        )
    return proc.stdout


def grab(pattern: str, text: str, label: str) -> float:
    m = re.search(pattern, text)
    if not m:
        raise SystemExit(f"FAIL: could not find {label} in program output.")
    return float(m.group(1))


def main() -> None:
    target = resolve_target(sys.argv[1] if len(sys.argv) > 1 else None)
    if not target.exists():
        raise SystemExit(f"FAIL: {target} does not exist.")
    out = run(target)
    print(out)

    # Finding 1: dot-product clusters are more imbalanced than Euclidean.
    dot_ratio = grab(r"\[\s*dot\][\s\S]*?imbalance ratio = ([\d.]+)", out, "dot imbalance ratio")
    euc_ratio = grab(r"\[euclidean\][\s\S]*?imbalance ratio = ([\d.]+)", out, "euclidean imbalance ratio")

    # Finding 2: graph wins unfiltered recall but collapses under selective filter.
    graph_unf = grab(r"Unfiltered recall@\d+:\s*graph=([\d.]+)", out, "graph unfiltered recall")
    ivf_unf = grab(r"IVF\(nprobe=\d+\)=([\d.]+)", out, "IVF unfiltered recall")
    graph_upd = grab(r"graph=([\d.]+) ms", out, "graph update time")
    ivf_upd = grab(r"IVF=([\d.]+) ms", out, "IVF update time")
    graph_filt = grab(r"graph=([\d.]+)\s+IVF=[\d.]+\s*\n-> IVF", out, "graph filtered recall")
    ivf_filt = grab(r"graph=[\d.]+\s+IVF=([\d.]+)\s*\n-> IVF", out, "IVF filtered recall")

    checks = [
        ("Finding 1: Euclidean clusters more balanced than dot product",
         euc_ratio < dot_ratio),
        ("Finding 2a: graph recall >= IVF recall (unfiltered)",
         graph_unf >= ivf_unf - 1e-9),
        ("Finding 2b: graph update cost > IVF update cost",
         graph_upd > ivf_upd),
        ("Finding 2c: IVF beats graph on selective filtered recall by a clear margin",
         ivf_filt - graph_filt > 0.10),
    ]

    print("-" * 60)
    ok = True
    for label, passed in checks:
        print(f"  [{'PASS' if passed else 'FAIL'}] {label}")
        ok = ok and passed
    print("-" * 60)
    if ok:
        print("All checks passed. You reproduced Airbnb's reasoning for choosing IVF.")
    else:
        raise SystemExit("Some checks failed — revisit the TODOs noted above.")


if __name__ == "__main__":
    main()
