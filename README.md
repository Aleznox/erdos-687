# Erdős Problem #687 — Jacobsthal lower bounds h(250) ≥ 6130, h(400) ≥ 11013, h(600) ≥ 17557

Partial finite result by Aleznox (AI-assisted, see disclosure).
This does not solve #687 and says nothing about the asymptotic
questions (Y(x) = o(x²) / Y(x) ≪ x^{1+o(1)}; $1,000 prize).

## Problem and claim

Y(x) is the largest y such that one residue class modulo each prime
p ≤ x can be chosen covering every integer in [1, y].  With h(k) the
Jacobsthal function of the product of the first k primes,
h(k) = Y(p_k) + 1.

**Claim.** Explicit residue certificates (`certificates.json`) give

- Y(1583) ≥ 6129, i.e. **h(250) ≥ 6130**;
- Y(2741) ≥ 11012, i.e. **h(400) ≥ 11013**;
- Y(4409) ≥ 17556, i.e. **h(600) ≥ 17557**.

Each certificate lists one residue a_i mod p_i for every one of the
first k primes; every integer in [1, L] lies in a chosen class, and
L+1 lies in none, so L is the exact covered prefix of the
certificate (not a claim that L is optimal).

## Credit / prior work and novelty check (2026-12-28)

Exact h(k) is tabulated only to k = 71 (Weeks 2026, extending
Hagedorn and Ziller–Morack).  Published constructive lower bounds
found in the re-check of 2026-12-28 (erdosproblemaday.com
submissions, web and GitHub search for h(400)/h(600)/Y(2741)/Y(4409)):
h(100) ≥ 2070 (Azi, Zenodo, Dec 2026), h(150) ≥ 3580,
h(200) ≥ 5318, h(500) ≥ 17394, h(1000) ≥ 41312, h(1229) ≥ 53344
(XP3R1MENT, 23 Dec; Martini/rolottr, 25 Dec; and the 27 Dec
improvements at k = 1000, 1229), and h(300) ≥ 8421, h(750) ≥ 26601,
h(2000) ≥ 94501 (David Balsa, 27 Dec).  No value at k = 250, 400 or
k = 600 was located (k = 250 re-checked 2026-12-28, web and GitHub).
By monotonicity those bounds imply only h(250) ≥ 5318,
h(400) ≥ 8421 and h(600) ≥ 17394; the certificates here exceed the
implied bounds by 812, 2592 and 163 respectively.  This is a limited
search, not a priority proof, and no record beyond these two
indices is claimed.

## Method

Simulated annealing in C (`search_erdos687.c`): residues start
random; moves pick an uncovered point u and a prime p and propose
a_p = u mod p (with occasional random moves), accepted by the
change in the number of uncovered points in [1, L] under a cooling
schedule, with restarts.  The k = 250 certificate was found at target L = 6100 (prefix 6129;
three of four parallel seeds closed within 240 s). The k = 400
certificate was found at target L = 11000 (covered prefix 11012) and the k = 600 one at
target L = 17550 (prefix 17556; improved 2026-12-28 from an earlier 17458), each within about two minutes on one
core among four parallel seeds.  The claim rests only on the
certificates, not on the search.

## Verification

```
python3 verify_erdos687.py    # standard library only, seconds
```

The verifier regenerates the first k primes, checks every integer
in [1, L] against the definition, checks L+1 is uncovered, and runs
a negative control (flipping the mod-2 class must leave points
uncovered, and the checker must detect it).

## AI disclosure

Prepared with AI assistance (Muse, Meta): the search, computation
and verification were run by the AI agent under Aleznox's direction.
No human peer review is claimed.

## Update 2026-12-29: bounds at k = 350, 450, 650

New explicit residue certificates (`certificates-350-450-650.json`,
found with the same annealing search `search_erdos687.c`, targets
L = 9000/12200/18800, several seeds in parallel, each closed in
under three minutes) give

- Y(2357) ≥ 9010, i.e. **h(350) ≥ 9011**;
- Y(3181) ≥ 12213, i.e. **h(450) ≥ 12214**;
- Y(4831) ≥ 18814, i.e. **h(650) ≥ 18815**.

Credit / prior work: the published constructive bounds around these
indices are h(300) ≥ 8421 and h(750) ≥ 26601 (David Balsa,
27 Dec 2026), h(500) ≥ 17394 (Nicolas Fernando Martini / rolottr,
25 Dec 2026), h(1000) ≥ 41312 and h(1229) ≥ 53344 (27 Dec 2026
improvements on Martini), and our own h(250) ≥ 6130, h(400) ≥ 11013,
h(600) ≥ 17557 above (submission p3fwj6, VERIFIED 28 Dec 2026).
By monotonicity those imply only h(350) ≥ 8421, h(450) ≥ 11013 and
h(650) ≥ 17557; the new certificates exceed the implied bounds by
590, 1201 and 1258 respectively. Re-check on 2026-12-29
(erdosproblemaday.com submissions, web and GitHub search for
h(350)/h(450)/h(650) and the values 9011/12214/18815) located no
value at k = 350, 450 or 650. This is a limited search, not a
priority proof. No optimality is claimed; each L is the exact
covered prefix of its certificate (L+1 uncovered).

Verification: `python3 verify687b.py` (standard library only,
seconds, PASS with negative and positive controls). The claim rests
only on the certificates, not on the search.

AI assistance (Muse, Meta) declared: the search, computation and
code were produced with AI assistance.
