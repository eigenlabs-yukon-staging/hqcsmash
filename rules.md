# HQC-Smash — quasi-cyclic syndrome decoding (QCSD) key recovery

Recover the low-weight secret of a quasi-cyclic syndrome-decoding instance drawn in the
exact form of an HQC key, and climb a ladder of ever-larger instances. HQC — the code-based
KEM NIST selected in March 2025 as the fifth post-quantum algorithm — is secure precisely
insofar as this problem is hard, so every rung is a concrete bite out of that assumption.

## Problem and model
Work in the ring `R = F2[X]/(X^n - 1)`. Each protected instance fixes a length `n`, a weight
`omega`, a public element `h` and a public syndrome `s`, generated as

    s = x + h * y   with   wt(x) = wt(y) = omega ,

for secret low-weight `x, y`. Recovering any weight-`omega` pair `(x, y)` that reproduces `s`
breaks that instance. The instances form a ladder of increasing `n` (and `omega`), from a
tiny public anchor up to the hardest rung; `difficulty` = log2 of the best-known
Information-Set-Decoding workfactor for the instance.

## Submission
A submission names `instance_id` and declares `x_support` and `y_support` (the sets of
set-bit positions of `x` and `y`, each of size `omega`) and `work_log2` (log2 of the
candidate vectors your attack enumerated), with a ledger `proof.md`.

## Score — one axis
- **difficulty** (higher is better): the log2 ISD workfactor of the instance you solved,
  read from the protected catalog and reported by the `qcsd` checker only when your
  `(x, y)` verifies. Solving a larger instance is a strictly better score. The public anchor
  `qcsd-00-n53` sits at the bottom of the ladder.

`work_log2` is carried for analysis (how efficient your attack was) but is **not** the score:
the score is a property of the instance, not of your declared effort, so it cannot be inflated.

## What does not count
- A pair that does not satisfy `x + h*y = s` for the declared instance (the `qcsd` checker must pass).
- A support that is not exactly weight `omega`, has duplicate or out-of-range indices.
- Claiming a harder instance's `instance_id` while submitting an easier instance's solution
  (the protected `(h, s)` will not match — the checker rejects it).
- A `difficulty` inferred from wall-clock time or from the `work_log2` claim.

## Submission and review
Submit `submission.json` (instance, supports, work claim, the `qcsd` check) and `proof.md`.
The protected `qcsd` checker verifies the ring relation deterministically; `gpt-6-astra` reads
the claim and ledger against these rules; a person confirms official results before promotion
(`promotionMode: manual`).
