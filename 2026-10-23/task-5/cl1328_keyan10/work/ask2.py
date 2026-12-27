from doc28 import *
assert h(log(9766))=='440945b171c400cddd8b4ea6c27ca4fde13c310815191984b1cb14e96bf03dce'
authenticated(9766)
assert 'PASS' in t(L/'review.txt')
doc('REQUEST_WF_CL1328',t(L/'ask28.txt').replace('delta.diff','delta_r2.diff'),dict(RC=R/'final28_r2.src',DI=R/'delta_r2.diff',NEW=log(9766),META=log(9766,'meta.json')))
