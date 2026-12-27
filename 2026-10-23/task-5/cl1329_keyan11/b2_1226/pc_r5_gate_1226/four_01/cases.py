"""Only the paper's collinear mm examples. A scalar denotes (x,0) in all 30 frames."""
from math import inf, nan

def paper(name, u, ps, pg, choices, ts, tg, n6_on=False):
    # Nonzero coordinate origins distinguish a displacement from an absolute position.
    # Both residuals have value -1; the independent scales specify the two fields.
    return dict(key=('paper', 6, name, 0, 'book-'+name), y=12+u, base=12,
                S=(13, ps, ts, -1), G=(17, pg, tg, -1),
                ledger=(('P','原',10), ('D','删',11)) +
                       tuple(('R',tag,10+d) for tag,d in zip('甲乙',choices)),
                n6_on=n6_on, n6_correction=-2 if n6_on else 0)

# C09 L23-25; C83 L24-27,41: keep the same bits in the zero-gain group example.
ARMS=(
    paper('11',5,3,1,(1,3),1,0),
    paper('10',1,2,2,(2,),1,2),
    paper('01',5,4,2,(1,4),4,1),
    paper('00',1,2,2,(2,),2,2),
    paper('index',5,2,1,(2,4),1,0),
    paper('closedG',5,4,2,(1,4),4,2,True),
)
# Reading a pair of keys checks consumption, not just counts.
GROUP_KEYS=('11','10','01','00')
# C09 L36; C83 L57,69-83. 'old' never enters the four-window table.
DIST=(
    paper('old',2,5,1,(3,5),1,0),
    paper('甲',2,7,1,(4,7),5,0),
    paper('乙',2,6,1,(4,6),5,0),
    paper('丙',2,5,1,(2,5),5,0),
    paper('丁',2,5,1,(3,5),5,0),
)
# C83 L45-51. Non-finites enter only the score comparator.
BOUNDARY=((2,1),(2,2),(2,-inf),(inf,2),(inf,-inf),(-inf,2),(-inf,-inf),(nan,2),(nan,-inf))
