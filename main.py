"""Minimum spanning tree solver (Kruskal + union-find), Python 3.13 stdlib only.

Reads the single case from /input/<id>.in and writes the exact MST total
weight (or -1 when the graph is disconnected) to /output/<id>.out.
Standard input and standard output are not used by the grader; when no
/input case is mounted the program reads stdin and prints the answer, for
local use only.
"""

import os
import sys

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def mst_total(data):
    """Exact MST total weight of the graph in `data`, or -1 if disconnected.

    `data` is the raw input bytes: `n m` then `m` lines of `u v w`.
    Weights are non-negative integers below 2**62; the total is exact
    (it can pass 2**63, so no fixed-width accumulator is used).
    Self-loops and duplicate edges are handled: a self-loop never joins
    two sets, a duplicate edge is simply considered in weight order.
    """
    toks = data.split()
    if len(toks) < 2:
        return -1
    n = int(toks[0])
    if n <= 1:
        return 0
    m = int(toks[1])
    if m <= 0:
        return -1
    nums = list(map(int, toks))
    # Edge endpoints/weights as parallel slices (C speed). Edges are
    # visited in weight order via an index sort: sorting indices by weight
    # with a C key function beats sorting (w, u, v) tuples, and the
    # union-find loop then reads the three arrays by index.
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    order = sorted(range(len(ws)), key=ws.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        u = us[i]
        v = vs[i]
        a = u
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        b = v
        while parent[b] != b:
            parent[b] = parent[parent[b]]
            b = parent[b]
        if a != b:
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a
            size[a] += size[b]
            total += ws[i]
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    name = None
    try:
        for entry in os.listdir(INPUT_DIR):
            if entry.endswith(".in"):
                name = entry
                break
    except OSError:
        name = None
    if name is None:
        # No mounted case: local convenience only.
        sys.stdout.write(str(mst_total(sys.stdin.buffer.read())) + "\n")
        return
    with open(os.path.join(INPUT_DIR, name), "rb") as f:
        data = f.read()
    ans = mst_total(data)
    with open(os.path.join(OUTPUT_DIR, name[:-3] + ".out"), "wb") as f:
        f.write(str(ans).encode("ascii") + b"\n")


if __name__ == "__main__":
    main()
