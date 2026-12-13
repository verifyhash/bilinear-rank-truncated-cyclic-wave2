#!/usr/bin/env python3
"""
Independent Zero-Dependency Verifier for Explicit Bilinear Multiplication Tensors
over F_2, F_3, and F_5 (Release 141).

For every tensor listed in tensors/index.json, this script verifies:
  1. SHA-256 digest of the tensor file matches tensors/index.json.
  2. Exact structural invariants: dimension d, rank R, symmetry (U = V),
     nonzero counts nnz(U), nnz(V), nnz(W), and zero dead terms.
  3. Exhaustive algebraic equality over all d^3 structure constants:
         sum_{r=1}^R u_{r,i} * v_{r,j} * w_{r,k} == [x^k](x^{i+j} mod M(x))  (mod q)
     for all 0 <= i, j, k < d, which proves exactness on all q^{2d} input pairs
     by F_q-bilinearity.
  4. Direct evaluation on 256 deterministic pseudorandom polynomial pairs mod M(x).
  5. Mandatory last-term mutation control (flipping one nonzero coordinate of the
     final term MUST fail structure-constant verification).
"""
import hashlib
import json
import pathlib
import random
import sys


def poly_mul_mod(a, b, mod, q):
    d = len(mod) - 1
    prod = [0] * (2 * d - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    prod[i + j] = (prod[i + j] + ai * bj) % q
    inv_lead = pow(mod[d], -1, q)
    for deg in range(2 * d - 2, d - 1, -1):
        c = prod[deg]
        if c:
            fac = (c * inv_lead) % q
            sh = deg - d
            for k in range(d + 1):
                prod[sh + k] = (prod[sh + k] - fac * mod[k]) % q
    return prod[:d]


def precompute_structure_constants(mod, q):
    d = len(mod) - 1
    rems = []
    cur = [1] + [0] * (d - 1)
    inv_lead = pow(mod[d], -1, q)
    for _ in range(2 * d - 1):
        rems.append(list(cur))
        nxt = [0] + cur
        lead = nxt[d]
        if lead:
            fac = (lead * inv_lead) % q
            for k in range(d):
                nxt[k] = (nxt[k] - fac * mod[k]) % q
        cur = nxt[:d]
    return rems


def parse_tensor_file(path, q, d):
    terms = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) != 3:
            raise ValueError(f"Malformed line in {path}: {raw!r}")
        if any(len(tok) != d for tok in parts):
            raise ValueError(f"Expected length {d} vectors in {path}: {raw!r}")
        u = [int(ch) for ch in parts[0]]
        v = [int(ch) for ch in parts[1]]
        w = [int(ch) for ch in parts[2]]
        if any(x < 0 or x >= q for vec in (u, v, w) for x in vec):
            raise ValueError(f"Entry out of range [0, {q-1}] in {path}")
        terms.append((u, v, w))
    return terms


def check_structure_constants(terms, rems, d, q):
    # Precompute nonzero indices per term for fast exact accumulation
    nz_u = [[i for i, x in enumerate(u) if x] for u, _, _ in terms]
    nz_v = [[j for j, x in enumerate(v) if x] for _, v, _ in terms]
    nz_w = [[(k, x) for k, x in enumerate(w) if x] for _, _, w in terms]
    acc = [[[0] * d for _ in range(d)] for _ in range(d)]
    for r, (u, v, _) in enumerate(terms):
        ws = nz_w[r]
        for i in nz_u[r]:
            ui = u[i]
            row_i = acc[i]
            for j in nz_v[r]:
                s = (ui * v[j]) % q
                cell = row_i[j]
                for k, wk in ws:
                    cell[k] = (cell[k] + s * wk) % q
    for i in range(d):
        for j in range(d):
            if acc[i][j] != rems[i + j]:
                return False, (i, j)
    return True, None


def eval_tensor(terms, a, b, d, q):
    out = [0] * d
    for u, v, w in terms:
        su = sum(ui * ai for ui, ai in zip(u, a)) % q
        if not su:
            continue
        sv = sum(vi * bi for vi, bi in zip(v, b)) % q
        if not sv:
            continue
        prod = (su * sv) % q
        for k, wk in enumerate(w):
            if wk:
                out[k] = (out[k] + prod * wk) % q
    return out


def main():
    root = pathlib.Path(__file__).resolve().parent
    idx_path = root / "tensors" / "index.json"
    index = json.loads(idx_path.read_text(encoding="utf-8"))
    entries = index["tensors"]
    if len(entries) != index["count"]:
        raise AssertionError("index.json count mismatch")

    rng = random.Random(20261213)
    for entry in entries:
        fpath = root / entry["file"]
        raw_bytes = fpath.read_bytes()
        sha = hashlib.sha256(raw_bytes).hexdigest()
        if sha != entry["sha256"]:
            raise AssertionError(f"SHA-256 mismatch for {entry['file']}")

        q = entry["field_q"]
        d = entry["dim"]
        mod = entry["modulus"]
        if len(mod) != d + 1 or mod[d] % q != 1:
            raise AssertionError(f"Modulus must be monic of degree {d} in {entry['file']}")

        terms = parse_tensor_file(fpath, q, d)
        if len(terms) != entry["rank"]:
            raise AssertionError(f"Rank mismatch in {entry['file']}: {len(terms)} vs {entry['rank']}")

        # Zero dead terms check
        for r, (u, v, w) in enumerate(terms):
            if not any(u) or not any(v) or not any(w):
                raise AssertionError(f"Dead term #{r} in {entry['file']}")

        # Exact symmetry and nnz metadata checks
        is_sym = all(u == v for u, v, _ in terms)
        if is_sym != entry["symmetric"]:
            raise AssertionError(f"Symmetry mismatch in {entry['file']}")
        nnz_u = sum(1 for u, _, _ in terms for x in u if x)
        nnz_v = sum(1 for _, v, _ in terms for x in v if x)
        nnz_w = sum(1 for _, _, w in terms for x in w if x)
        if (nnz_u, nnz_v, nnz_w) != (entry["nnz_U"], entry["nnz_V"], entry["nnz_W"]):
            raise AssertionError(f"nnz mismatch in {entry['file']}")

        # Exhaustive d^3 structure-constant check
        rems = precompute_structure_constants(mod, q)
        ok, bad = check_structure_constants(terms, rems, d, q)
        if not ok:
            raise AssertionError(f"Structure-constant mismatch in {entry['file']} at {bad}")

        # 256 deterministic pseudorandom product checks
        for _ in range(256):
            a = [rng.randrange(q) for _ in range(d)]
            b = [rng.randrange(q) for _ in range(d)]
            got = eval_tensor(terms, a, b, d, q)
            want = poly_mul_mod(a, b, mod, q)
            if got != want:
                raise AssertionError(f"Random product mismatch in {entry['file']}")

        # Mandatory last-term mutation control (must fail!)
        mutated = [(list(u), list(v), list(w)) for u, v, w in terms]
        last_w = mutated[-1][2]
        nz_k = next(k for k, x in enumerate(last_w) if x != 0)
        last_w[nz_k] = (last_w[nz_k] + 1) % q
        ok_mut, _ = check_structure_constants(mutated, rems, d, q)
        if ok_mut:
            raise AssertionError(f"Mutation control unexpectedly passed for {entry['file']}")

        print(
            f"[PASS] {entry['file']:34s} | F_{q} d={d:2d} R={len(terms):2d} "
            f"sym={'Yes' if is_sym else 'No ':3s} nnz=({nnz_u:3d},{nnz_v:3d},{nnz_w:3d}) | d^3 + 256 rnd + mut-fail OK"
        )

    print(f"\nALL {len(entries)} TENSORS VERIFIED EXACTLY (0 dead terms, all d^3 structure constants, 256 random pairs, mutation controls passed).")


if __name__ == "__main__":
    main()
