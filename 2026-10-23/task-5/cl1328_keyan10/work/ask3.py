from doc28 import *
assert h(log(9766))=='440945b171c400cddd8b4ea6c27ca4fde13c310815191984b1cb14e96bf03dce'
authenticated(9766)
assert 'PASS' in t(L/'review.txt')
doc('REQUEST_WF_CL1328_r2',t(L/'ask28.txt').replace('a047d1a9b10086e995863a5cffd1b30859b88a29db51b70ced89a8ac8c11e759','以附件 WF21.json 的 code 全部条目为准 {CTREE}').replace('delta.diff','delta_r2.diff'),dict(CTREE=N/'cpu/wf24/WF21.json',RC=R/'final28_r2.src',DI=R/'delta_r2.diff',NEW=log(9766),META=log(9766,'meta.json')))
