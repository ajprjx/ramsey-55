"""Sound symmetry breaking for rooted_sat: the vertices of W are interchangeable
(A and v are fixed), so any solution can be relabelled within W so that the
A-neighbourhood vectors (N(w)∩A as 0/1 vectors over the fixed columns 0..k-1)
are lexicographically non-decreasing in w.  Encoded with a standard
equal-prefix chain (aux var e_p = 'prefix equal so far')."""


def lex_leq(a, b, top):
    cl = []; e = top + 1; top += 1; cl.append([e])
    for p in range(len(a)):
        cl.append([-e, -a[p], b[p]])
        if p + 1 < len(a):
            n = top + 1; top += 1
            cl.append([-e, a[p], b[p], n]); cl.append([-e, -a[p], -b[p], n]); e = n
    return cl, top


def add_sb(var, cl, k, N=42):
    top = len(var); out = list(cl)
    rows = {w: [var[(i, w)] for i in range(k)] for w in range(k, N)}
    for w in range(k, N - 1):
        c, top = lex_leq(rows[w], rows[w + 1], top); out += c
    return out
