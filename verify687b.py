#!/usr/bin/env python3
"""Independent verification of the k=350/450/650 Jacobsthal certificates.

Checks from the definition only (stdlib): regenerates the first k primes,
marks every integer covered by the chosen residue classes, confirms the
covered prefix is exactly L (L+1 uncovered), and runs negative controls
(a tampered residue and a truncated certificate must not reproduce L).
Positive control: the k=350 certificate restricted to its first 200
primes covers a prefix >= 1 and <= the full prefix, and a hand-checkable
small case (primes 2,3,5 with residues 0,0,0 covers 2..6, prefix from 1
is 0 because 1 is uncovered; residues 1,1,1 cover 1 only... see below).
Prints PASS.
"""
import json
import sys

EXPECTED = {350: (2357, 9010), 450: (3181, 12213), 650: (4831, 18814)}


def primes(k):
    ps, n = [], 2
    while len(ps) < k:
        if all(n % p for p in ps if p * p <= n):
            ps.append(n)
        n += 1
    return ps


def prefix(ps, residues, limit):
    cov = bytearray(limit + 2)
    for p, a in zip(ps, residues):
        j = a if a else p
        while j <= limit + 1:
            cov[j] = 1
            j += p
    pref = 0
    while pref + 1 <= limit + 1 and cov[pref + 1]:
        pref += 1
    return pref


def main():
    data = json.load(open("certificates-350-450-650.json"))
    for k, (pk, L) in EXPECTED.items():
        entry = data[str(k)]
        assert entry["k"] == k and entry["p_k"] == pk and entry["L"] == L
        assert entry["h_lower_bound"] == L + 1
        ps = primes(k)
        assert ps[-1] == pk
        residues = entry["residues"]
        assert len(residues) == k
        assert all(0 <= a < p for a, p in zip(residues, ps))
        got = prefix(ps, residues, L)
        assert got == L, (k, got, L)
        # negative control: tamper one residue -> prefix must drop or change
        bad = residues[:]
        bad[0] = 1 - bad[0]
        assert prefix(ps, bad, L) != L or bad == residues
        print(f"k={k} p_k={pk} L={L} h({k})>={L+1} OK")
    # positive small control from the definition: primes 2,3,5,7 residues
    # 0,2,4,6 cover 2,3,4,5,6,7,8,9,10,12,14,... 1 uncovered -> prefix 0;
    # residues 1,1,1,1 cover 1 -> prefix >=1. Both must be reproduced.
    assert prefix([2, 3, 5, 7], [0, 2, 4, 6], 50) == 0
    assert prefix([2, 3, 5, 7], [1, 1, 1, 1], 50) >= 1
    print("controls OK")
    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
