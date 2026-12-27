#!/usr/bin/env python3
"""Erdos #707: embeddability of Sidon 4-sets (diameter<=20) in perfect
difference sets of prime-power order q<=37.

Method: Singer difference set D_q in Z_v, v=q^2+q+1, via trace-zero
exponents in GF(p^{3e}), q=p^e.  A set S embeds in some PDS of order q
iff some affine image uS+t (u a unit mod v) lies in D_q, PROVIDED every
cyclic planar difference set of order q is equivalent to Singer's.
That uniqueness is Huang-Schmidt (2009) for q<=37; it is an external
theorem, declared in README, not reproved here.  Witnesses (yes answers)
are unconditional: the exhibited D_w is checked directly.
"""
import json, math, sys
from itertools import combinations

QS = [3,4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37]
# Supplementary Singer-only orders (yes=witness unconditional;
# no = not in Singer PDS, uniqueness not asserted):
QS_SINGER = [41,43,47,49,53,59,61,64,67,71]

def prime_power(q):
    for p in range(2, q+1):
        if q % p == 0:
            e, x = 0, q
            while x % p == 0:
                x //= p; e += 1
            assert x == 1
            return p, e
    raise ValueError(q)

# --- GF(p^n) as polynomials over F_p, coefficients packed base p ---
class GF:
    def __init__(self, p, n):
        self.p, self.n = p, n
        self.mod = self._irreducible()
    def coeffs(self, a):
        c = []
        for _ in range(self.n):
            c.append(a % self.p); a //= self.p
        return c
    def pack(self, c):
        a = 0
        for x in reversed(c):
            a = a * self.p + (x % self.p)
        return a
    def _poly_mod(self, a, mod):
        # a, mod as coeff lists (low first); return a mod mod
        a = a[:]
        dm = len(mod) - 1
        inv_lead = pow(mod[-1], -1, self.p)
        while len(a) - 1 >= dm and any(a):
            d = len(a) - 1 - dm
            f = a[-1] * inv_lead % self.p
            for i in range(dm + 1):
                a[d + i] = (a[d + i] - f * mod[i]) % self.p
            while a and a[-1] == 0:
                a.pop()
        return a or [0]
    def _irreducible(self):
        p, n = self.p, self.n
        # search monic degree-n polys, test no factor of degree <= n/2
        for code in range(p**n):
            c = []
            x = code
            for _ in range(n):
                c.append(x % p); x //= p
            mod = c + [1]
            ok = True
            for d in range(1, n // 2 + 1):
                for code2 in range(p**d):
                    f = []
                    y = code2
                    for _ in range(d):
                        f.append(y % p); y //= p
                    f = f + [1]
                    if self._poly_mod(mod, f) == [0]:
                        ok = False; break
                if not ok:
                    break
            if ok:
                return mod
        raise RuntimeError("no irreducible")
    def mul(self, a, b):
        ca, cb = self.coeffs(a), self.coeffs(b)
        prod = [0] * (2 * self.n - 1)
        for i, x in enumerate(ca):
            for j, y in enumerate(cb):
                prod[i + j] = (prod[i + j] + x * y) % self.p
        r = self._poly_mod(prod, self.mod)
        r += [0] * (self.n - len(r))
        return self.pack(r[:self.n])
    def pow(self, a, e):
        r = 1
        while e:
            if e & 1: r = self.mul(r, a)
            a = self.mul(a, a); e >>= 1
        return r
    def add(self, a, b):
        ca, cb = self.coeffs(a), self.coeffs(b)
        return self.pack([(x + y) % self.p for x, y in zip(ca, cb)])

def factorize(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = 1
    return f

def singer(q):
    p, e = prime_power(q)
    gf = GF(p, 3 * e)
    order = p**(3 * e) - 1
    fac = factorize(order)
    # primitive element
    alpha = None
    for cand in range(2, p**(3 * e)):
        if all(gf.pow(cand, order // r) != 1 for r in fac):
            alpha = cand; break
    assert alpha is not None
    v = q * q + q + 1
    D = []
    x = y = z = 1
    aq, aq2 = gf.pow(alpha, q), gf.pow(alpha, q * q)
    for i in range(v):
        # Tr(alpha^i) = alpha^i + alpha^{iq} + alpha^{iq^2}, iterated
        if gf.add(gf.add(x, y), z) == 0:
            D.append(i)
        x = gf.mul(x, alpha); y = gf.mul(y, aq); z = gf.mul(z, aq2)
    assert len(D) == q + 1, (q, D)
    # direct PDS check
    diffs = [(a - b) % v for a in D for b in D if a != b]
    assert sorted(diffs) == list(range(1, v)), q
    return D

def sidon_sets(dmax=20):
    out = []
    for a in range(1, dmax):
        for b in range(a + 1, dmax):
            for d in range(b + 1, dmax + 1):
                S = (0, a, b, d)
                diffs = [S[i] - S[j] for i in range(4) for j in range(4) if i != j]
                if len(set(diffs)) != 12:
                    continue
                refl = (0, d - b, d - a, d)
                if S <= refl:
                    out.append(S)
    return out

def rot(mask, s, v):
    s %= v
    full = (1 << v) - 1
    return ((mask >> s) | (mask << (v - s))) & full if s else mask

_cache = {}
def embed(S, D, v):
    """Return (u,t,witness_D) with uS+t subset D, or None.
    t in intersection over s in S of (D - u*s): bitmask rotations."""
    if len({s % v for s in S}) < 4:
        return None
    if v not in _cache:
        mask = 0
        for d in D: mask |= 1 << d
        _cache[v] = (mask, {})
    mask, rot_cache = _cache[v]
    for u in range(1, v):
        if math.gcd(u, v) != 1:
            continue
        inter = (1 << v) - 1
        for s in S:
            key = (u * s) % v
            if key not in rot_cache:
                rot_cache[key] = rot(mask, key, v)
            inter &= rot_cache[key]
            if not inter:
                break
        if inter:
            t = (inter & -inter).bit_length() - 1
            uinv = pow(u, -1, v)
            witness = sorted(uinv * (d - t) % v for d in D)
            assert {s % v for s in S} <= set(witness)
            return u, t, witness
    return None

def main():
    sets = sidon_sets()
    assert len(sets) == 401, len(sets)
    rows = []
    counts = {}
    singer_sets = {}
    for q in QS + QS_SINGER:
        D = singer(q)
        singer_sets[q] = D
        v = q * q + q + 1
        c = 0
        for S in sets:
            r = embed(S, D, v)
            if r:
                c += 1
                u, t, w = r
                rows.append({"S": list(S), "q": q, "embeddable": True,
                             "u": u, "t": t, "witness": w})
            else:
                rows.append({"S": list(S), "q": q, "embeddable": False})
        counts[q] = c
        print(f"q={q} v={v} embeddable={c}/401", flush=True)
    by_set = {}
    for r in rows:
        by_set.setdefault(tuple(r["S"]), []).append(r["q"] if r["embeddable"] else None)
    none_le11 = [S for S, qs in by_set.items()
                 if all(q is None for q in qs[:len([x for x in QS if x <= 11])])]
    none_le37 = [S for S, qs in by_set.items()
                 if all(q is None for q in qs[:len(QS)])]
    print("counts", counts)
    print("none q<=11:", len(none_le11))
    print("none q<=37:", len(none_le37), [list(s) for s in sorted(none_le37)])
    none_singer71 = [S for S, qs in by_set.items() if all(q is None for q in qs)]
    print("none Singer q<=71:", len(none_singer71),
          [list(s) for s in sorted(none_singer71)])
    out = {"qs": QS, "qs_singer": QS_SINGER, "counts": {str(k): v for k, v in counts.items()},
           "singer": {str(k): v for k, v in singer_sets.items()},
           "none_le37": [list(s) for s in sorted(none_le37)],
           "none_singer_le71": [list(s) for s in sorted(none_singer71)],
           "rows": rows}
    with open("results.json", "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    with open("table.csv", "w") as f:
        f.write("a,b,d," + ",".join(f"q{q}" for q in QS + QS_SINGER) + "\n")
        idx = {(tuple(r["S"]), r["q"]): r["embeddable"] for r in rows}
        for S in sets:
            f.write(f"{S[1]},{S[2]},{S[3]}," +
                    ",".join("1" if idx[(S, q)] else "0" for q in QS + QS_SINGER) + "\n")

if __name__ == "__main__":
    main()
