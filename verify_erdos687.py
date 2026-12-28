#!/usr/bin/env python3
"""Verify the Erdős #687 residue certificates in certificates.json.

For each certificate (k, p_k, L, residues): the residues are one class
a_i mod p_i for each of the first k primes p_i, and every integer in
[1, L] lies in at least one chosen class.  Hence Y(p_k) >= L and the
primorial Jacobsthal function h(k) >= L + 1.  Standard library only.
"""
import json, os, sys

def first_primes(k):
    ps, n = [], 2
    while len(ps) < k:
        if all(n % p for p in ps if p * p <= n):
            ps.append(n)
        n += 1 if n == 2 else 2
    return ps

def uncovered(residues, primes, L):
    return [j for j in range(1, L + 1)
            if all(j % p != a for a, p in zip(residues, primes))]

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    certs = json.load(open(os.path.join(here, "certificates.json")))
    assert len(certs) == 3
    for c in certs:
        k, L, res = c["k"], c["L"], c["residues"]
        ps = first_primes(k)
        assert ps[-1] == c["p_k"], (k, ps[-1], c["p_k"])
        assert len(res) == k and all(0 <= a < p for a, p in zip(res, ps))
        bad = uncovered(res, ps, L)
        assert not bad, (k, bad[:10])
        # the stated L is the exact covered prefix of this certificate
        assert all((L + 1) % p != a for a, p in zip(res, ps))
        # negative control: flipping the mod-2 class must be detected
        broken = res[:]; broken[0] = 1 - broken[0]
        assert uncovered(broken, ps, L), "negative control not detected"
        print(f"k={k} p_k={ps[-1]} L={L}: [1,{L}] covered, "
              f"{L+1} uncovered, control OK  =>  h({k}) >= {L+1}")
    print("PASS")

if __name__ == "__main__":
    main()
