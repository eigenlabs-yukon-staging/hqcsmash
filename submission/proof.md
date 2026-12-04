# Ledger — anchor solve of qcsd-00-n53

**Instance.** `qcsd-00-n53`: n = 53, omega = 4, public `h`, `s` in the protected catalog.

**Solution.** x_support = [0, 22, 31, 46], y_support = [5, 11, 13, 49]; wt(x) = wt(y) = 4.

**Verification.** Computing `h * y` in F2[X]/(X^53 - 1) (the XOR of `h` cyclically rotated by
each j in y_support) and adding `x` reproduces the protected syndrome `s` exactly. The `qcsd`
checker recomputes this and returns passed: true, difficulty = 19.87.

**Work.** This anchor was found by a straight Prange information-set-decoding search over the
2n = 106 positions for a weight-2*omega = 8 error; the enumeration cost is about
work_log2 = 20, consistent with the instance's difficulty. The anchor is published as the
floor of the ladder; scored competition is on the larger rungs.
