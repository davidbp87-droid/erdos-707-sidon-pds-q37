# Erdős problem #707 — Sidon 4-sets in perfect difference sets, orders q ≤ 37 (exact) and Singer q ≤ 71

Finite partial result only. This does not solve Erdős problem #707, is
not prize-eligible, and says nothing about orders q > 71 or about
non-Singer perfect difference sets of order > 37.

## Problem and prior work (declared)

Erdős problem #707 ($1000 prize) asks whether every finite Sidon set
extends to a perfect difference set (PDS) modulo q²+q+1. The general
statement is false: Alexeev–Mixon (arXiv:2510.19804; PNAS 2026) showed
{1,2,4,8,13} does not extend, and Hall (1947) had {1,3,9,10,13}.
Size ≤ 3 always extends (Sawin); size 4 remains open. Mueller showed
A={0,1,3,11} and B={0,1,4,11}, with all dilations/reflections, embed
in no Singer (Desarguesian) PDS of any order. Tong Niu's
arXiv:2604.25214 (withdrawn as duplicating Mueller) reported counts of
extending size-4 sets in [0,N], N≤50, but no per-order table.
David Balsa's earlier census (Erdős Problem a Day submission 6iqfuf,
VERIFIED 2026-12-26) decided embeddability for the 401 four-element
Sidon sets {0,a,b,d}, d≤20, up to translation/reflection, for prime
powers m≤11 by brute-force backtracking: 264 embed for some m≤11,
137 for none.

Novelty check 2026-12-27, before computing: OEIS A333852 (Singer
representatives; no embeddability census located in its data/Links),
Erdős Problem a Day December 2026 (only the m≤11 census above),
Zenodo/DataCite searches (no per-order census for q>11 located),
teorth/erdosproblems issues search (none located). Negative searches
are not a priority proof.

## Claim

For the same 401 sets, embeddability in a PDS of prime-power order q
(the image of S in Z_{q²+q+1} contained in a PDS) is decided for every
prime power q≤37. Counts of embeddable sets (of 401):

| q | 3 | 4 | 5 | 7 | 8 | 9 | 11 | 13 | 16 | 17 | 19 | 23 | 25 | 27 | 29 | 31 | 32 | 37 |
|---|---|---|---|---|---|---|---|----|----|----|----|----|----|----|----|----|----|----|
| # | 32 | 20 | 84 | 68 | 34 | 44 | 100 | 64 | 17 | 109 | 71 | 100 | 29 | 43 | 90 | 72 | 20 | 67 |

The q≤11 counts and the full yes/no table reproduce the earlier
brute-force census exactly. Of the 137 sets embedding for no q≤11,
117 embed for some prime power 13≤q≤37; exactly **20 embed for no
prime power q≤37**:

{0,1,3,11}, {0,1,4,11}, {0,1,5,16}, {0,1,7,12}, {0,1,7,20},
{0,1,9,13}, {0,1,13,19}, {0,1,14,17}, {0,1,14,18}, {0,2,7,13},
{0,3,4,20}, {0,3,10,16}, {0,3,12,16}, {0,3,13,19}, {0,4,5,14},
{0,4,7,13}, {0,4,7,16}, {0,5,7,18}, {0,6,7,16}, {0,7,11,20}.

Supplementary Singer-only data (yes = explicit witness, unconditional;
no = not contained in any affine image of the Singer PDS, with no
uniqueness assertion): for q = 41,43,47,49,53,59,61,64,67,71 the
embeddable counts are 115, 67, 103, 40, 87, 130, 81, 13, 75, 110.
After q≤71 exactly three of the 401 sets have embedded in no Singer
PDS tested: {0,1,3,11}, {0,1,4,11} (Mueller's pair, known for all q)
and {0,4,7,13}. No claim is made that the last one fails for larger
q or for non-Singer PDS.

## Method and the external theorem it rests on

Singer PDS D_q ⊂ Z_v, v=q²+q+1, is constructed as trace-zero exponents
in GF(p^{3e}), q=p^e (census.py), and checked directly to be a PDS.
S embeds in an affine image of D_q iff uS+t⊆D_q for some unit u mod v
and shift t, tested by bitmask rotation intersection; a witness PDS
containing S mod v is recorded for every yes (results.json).

Exactness of the *no* answers for q≤37 rests on the external theorem
of Huang–Schmidt (2009): every cyclic projective plane of order ≤37
is Desarguesian, i.e. every cyclic planar difference set of order
q≤37 is equivalent (multiplier + translate) to a Singer set. That
theorem is cited, not reproved here. Yes answers and all Singer-only
statements are unconditional.

## Verification

verify.py: every recorded witness is a genuine PDS containing S mod v
(1885 witnesses in total); counts recount;
the prior m≤11 brute-force table (prior_table_m_le_11.csv) is
reproduced exactly for all 401 sets; an independent reverse route —
enumerating all affine images uD+t and testing containment — agrees
401/401 for q=13,16,17,19; negative controls: Mueller's A, B and
reflections embed for no tested q, {0,1,3,7} (Alexeev–Mixon's
{1,2,4,8}) embeds for no prime q but does for q=8, a tampered witness
is rejected, a non-Sidon set is excluded. Clean-copy run: see
clean_test.log.

## Reproduce

    ./run.sh        # census.py then verify.py (nice -n 10, a few minutes)

## Disclosure

AI assistance by Muse (Meta) Spark 1.3 wrote and ran the code and
checks. David Balsa authorised this work and publication and did not
personally check the mathematics. Not peer reviewed.
Publication consent: yes.
Signed: David Balsa <davidbp87@gmail.com> (GitHub davidbp87-droid).
