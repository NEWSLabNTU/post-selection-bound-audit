from pathlib import Path
from hashlib import sha256
from difflib import unified_diff
D=Path(__file__).resolve().parent
J=D.parents[1]/"cl1329_keyan11/newnum/a03/r2/numeric_a03/cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py"
b=J.read_bytes()
pin='54ec7b5fbdca31d224443836ac086b1bfdcd02e346e5e5b43e977aa4aea63a77'
print("input",sha256(b).hexdigest(),"expected",pin)
assert sha256(b).hexdigest()==pin
old=b.decode()
a='    if (type(gt) is np.ndarray and gt.dtype == np.float64 and len(rows) > 0 and\n            all(type(x[1]) is np.ndarray and x[1].dtype == np.float64 and x[1].shape == (6, 30, 2)\n'
assert old.count(a)==1
new=old.replace(a,'''    # T1 only. A dtype conversion with copy=True can preserve Fortran order.
    # Noncanonical inputs keep the original row-wise reductions below.
    if (type(gt) is np.ndarray and gt.dtype == np.float64 and len(rows) > 0 and
            gt.flags.c_contiguous and gt.flags.aligned and gt.strides == (16, 8) and
            all(type(x[1]) is np.ndarray and x[1].dtype == np.float64 and x[1].shape == (6, 30, 2)
                and x[1].flags.c_contiguous and x[1].flags.aligned and x[1].strides == (480, 16, 8)
''')
for n,x in [('reader_r2.py',new),('layout.diff',''.join(unified_diff(old.splitlines(True),new.splitlines(True),'a03','T1')))]:
    with (D/n).open('xb') as f:f.write(x.encode())
    print(n,sha256((D/n).read_bytes()).hexdigest())
