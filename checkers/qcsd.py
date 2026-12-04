# -*- coding: utf-8 -*-
# HQC-Smash protected checker (QCSD key recovery).
# Reads {"instance_id": str, "x_support": [int], "y_support": [int], "work_log2": int}
# on stdin. Loads the protected instance catalog, verifies that (x, y) are weight-omega
# and that  x + h*y = s  in R = F2[X]/(X^n - 1), and reports the instance difficulty
# (computed at build time, read from the catalog) plus the declared work_log2.
# stdlib only; no network. The SCORED field (difficulty) is a property of the instance,
# emitted only on a verified solve, so it cannot be inflated by the submitter.
import json, os, sys

def _load_catalog():
    here = os.path.dirname(os.path.abspath(__file__))
    roots = ["/snapshot/files", here, os.path.dirname(here), os.getcwd()]
    seen = set()
    for root in roots:
        if not root or root in seen or not os.path.isdir(root):
            continue
        seen.add(root)
        for dirpath, _dirs, files in os.walk(root):
            if "catalog.json" in files:
                try:
                    with open(os.path.join(dirpath, "catalog.json"), "r", encoding="utf-8") as f:
                        return json.load(f)
                except (OSError, ValueError):
                    continue
    return None

def _rotl(a, j, n, mask):
    j %= n
    if j == 0:
        return a & mask
    return ((a << j) | (a >> (n - j))) & mask

def _ringmul(a, supp_b, n, mask):
    acc = 0
    for j in supp_b:
        acc ^= _rotl(a, j, n, mask)
    return acc

def _valid_support(supp, n, omega):
    if not isinstance(supp, list) or len(supp) != omega:
        return None
    s = set()
    for v in supp:
        if not isinstance(v, int) or isinstance(v, bool) or v < 0 or v >= n:
            return None
        s.add(v)
    if len(s) != omega:          # duplicates -> not weight omega
        return None
    return s

def main():
    fail = {"passed": False, "instance_id": "", "difficulty": 0, "n": 0,
            "omega": 0, "work_log2": 0, "verified": False}
    try:
        data = json.load(sys.stdin)
    except Exception:
        print(json.dumps(fail)); return
    cat = _load_catalog()
    if cat is None:
        print(json.dumps(fail)); return
    byid = {c["instance_id"]: c for c in cat.get("instances", [])}

    iid = data.get("instance_id", "")
    xs = data.get("x_support", None)
    ys = data.get("y_support", None)
    work = data.get("work_log2", None)

    inst = byid.get(iid) if isinstance(iid, str) else None
    if inst is None:
        print(json.dumps(fail)); return
    n = int(inst["n"]); omega = int(inst["omega"]); mask = (1 << n) - 1
    nbytes = (n + 7)//8

    xset = _valid_support(xs, n, omega)
    yset = _valid_support(ys, n, omega)
    work_ok = isinstance(work, int) and not isinstance(work, bool) and 0 <= work <= 256
    if xset is None or yset is None:
        print(json.dumps(dict(fail, instance_id=iid, n=n, omega=omega))); return

    try:
        h = int.from_bytes(bytes.fromhex(inst["h_hex"]), "big") & mask
        s = int.from_bytes(bytes.fromhex(inst["s_hex"]), "big") & mask
    except Exception:
        print(json.dumps(fail)); return

    xint = 0
    for i in xset:
        xint |= (1 << i)
    hy = _ringmul(h, yset, n, mask)
    verified = ((hy ^ xint) == s)

    passed = bool(verified and work_ok)
    difficulty = float(inst["difficulty_log2"]) if passed else 0
    print(json.dumps({
        "passed": passed,
        "instance_id": iid,
        "difficulty": difficulty,
        "n": n,
        "omega": omega,
        "work_log2": int(work) if work_ok else 0,
        "verified": bool(verified),
    }))

if __name__ == "__main__":
    main()
