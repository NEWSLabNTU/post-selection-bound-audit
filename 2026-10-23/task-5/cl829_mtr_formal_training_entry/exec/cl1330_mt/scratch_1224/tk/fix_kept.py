import sys
from pathlib import Path
p = Path(sys.argv[1]); t = p.read_text('utf-8')
a = t.index("    check('%d C-eval gives the stored baseline'"); b = t.index("    check('%d replacements per window, and one value each'")
t = t[:a] + """    base = loss(S0, y) - loss(S0 - c, y)                 # the gain of C-eval against the uncorrected S0, as the total of every policy is stored
    check('%d the stored errors of S0, and the stored gain of C-eval, come out from the ledger, the truth and this C-eval' % seed,
          [bool((np.abs(a - b) < TOL).all()) for a, b in ((pr[1]['errors'], loss(S0, y)), (st[1]['baseline'], base))], [True, True])
""" + t[b:]
a = t.index("def sign_of("); b = t.index("def fakes(")
t = t[:a] + t[b:]
p.write_text(t, 'utf-8', newline='\n')
