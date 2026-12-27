#!/usr/bin/env python3
"""Independent verification: witnesses, counts, prior m<=11 table,
affine-transform enumeration (reverse route) for q=13,16,17,19,
negative controls."""
import csv, json, math

res = json.load(open("results.json"))
QS = res["qs"] + res["qs_singer"]; rows = res["rows"]
idx = {(tuple(r["S"]), r["q"]): r for r in rows}

def is_pds(D, v):
    return (len(D) == len(set(D)) and
            sorted((a - b) % v for a in D for b in D if a != b) == list(range(1, v)))

# 1. Singer sets and every witness are genuine PDS containing S mod v
for q in QS:
    v = q * q + q + 1
    assert is_pds(res["singer"][str(q)], v), q
nwit = 0
for r in rows:
    if r["embeddable"]:
        v = r["q"]**2 + r["q"] + 1
        assert is_pds(r["witness"], v), r
        assert {s % v for s in r["S"]} <= set(r["witness"]), r
        nwit += 1
print(f"witnesses OK: {nwit}")

# 2. counts recount
sets = sorted({tuple(r["S"]) for r in rows})
assert len(sets) == 401
for q in QS:
    c = sum(1 for S in sets if idx[(S, q)]["embeddable"])
    assert c == res["counts"][str(q)], (q, c)
print("counts OK:", res["counts"])

# 3. prior brute-force census m<=11 (David, EPAD 6iqfuf VERIFIED)
prior = {}
with open("prior_table_m_le_11.csv") as f:
    for row in csv.DictReader(f):
        S = (0, int(row["a"]), int(row["b"]), int(row["d"]))
        prior[S] = {int(x) for x in row["embeddable_m_le_11"].split()} \
            if row["embeddable_m_le_11"] else set()
assert set(prior) == set(sets)
for S in sets:
    mine = {q for q in QS if q <= 11 and idx[(S, q)]["embeddable"]}
    assert mine == prior[S], (S, mine, prior[S])
print("prior m<=11 table reproduced exactly (401 sets)")

# 4. Reverse route: enumerate ALL affine images uD+t, test containment.
for q in [13, 16, 17, 19]:
    v = q * q + q + 1
    D = res["singer"][str(q)]
    images = []
    for u in range(1, v):
        if math.gcd(u, v) != 1:
            continue
        uD = [u * d % v for d in D]
        for t in range(v):
            images.append({(x + t) % v for x in uD})
    for S in sets:
        Sr = {s % v for s in S}
        yes = len(Sr) == 4 and any(Sr <= im for im in images)
        assert yes == idx[(S, q)]["embeddable"], (q, S, yes)
    print(f"reverse affine enumeration q={q}: {len(images)} images, 401/401 agree")

# 5. Negative / known controls
none37 = [tuple(s) for s in res["none_le37"]]
assert len(none37) == 20
for S in [(0,1,3,11), (0,1,4,11), (0,7,10,11), (0,8,10,11)]:
    # Mueller: A, B and reflections embed in no Singer PDS, any q
    if S in sets:
        assert S in none37, S
# Alexeev-Mixon: {1,2,4,8}={0,1,3,7}+1 embeds for no prime q; yes q=8 (mod 73)
S = (0, 1, 3, 7)
for q in QS:
    prime = all(q % d for d in range(2, q))
    if prime:
        assert not idx[(S, q)]["embeddable"], q
assert idx[(S, 8)]["embeddable"]
# tampered witness must fail PDS check
r = next(r for r in rows if r["embeddable"] and r["q"] == 13)
bad = r["witness"][:]; bad[0] = (bad[0] + 1) % 183
assert not is_pds(bad, 183)
# non-Sidon control: repeated difference
S = (0, 1, 2, 4)
diffs = [S[i] - S[j] for i in range(4) for j in range(4) if i != j]
assert len(set(diffs)) < 12 and S not in sets
assert [tuple(s) for s in res["none_singer_le71"]] == \
    [(0,1,3,11),(0,1,4,11),(0,4,7,13)]
print("none Singer q<=71 = 3 sets OK")
print("negative controls OK")
print("ALL CHECKS PASS")
