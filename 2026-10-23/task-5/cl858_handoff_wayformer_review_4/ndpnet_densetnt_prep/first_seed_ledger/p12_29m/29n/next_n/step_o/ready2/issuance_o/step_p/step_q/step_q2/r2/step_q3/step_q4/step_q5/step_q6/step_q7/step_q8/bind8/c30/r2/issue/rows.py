import json,sys
from pathlib import Path
from hashlib import sha256
def row(name,value):
    assert set(value)=={'$tuple'}
    a,b,c,d=value['$tuple']
    assert all(type(x) is int and x>=0 for x in (a,b,c,d))
    assert (a-b,c-d)=={'other_control':(8667136,12),'other_private':(65536,5)}[name]
    return a,b,c,d
if sys.argv[1]=='test':
    assert row('other_private',{'$tuple':[65536,0,5,0]})==(65536,0,5,0)
    try:row('other_private',{'$tuple':[65536,1,5,0]})
    except AssertionError:print('changed credit denied')
    else:raise ValueError
else:
    top=Path(json.load(sys.stdin))
    a=json.loads((top/'keeper_30c.stage').read_bytes())
    assert a['order']=='380caf1345ecd04c93001aaacb7e079170003037f8ad429cb2a0bbf44f8f1a8d'
    assert a['approval']==sha256((top/'review_30c.stage').read_bytes()).hexdigest()
    assert a['holder']['epoch']=='P12_ND_29Q06_E30C'
    rows=a['review']['rows']
    assert set(rows)=={'other_control','other_private'}
    checked=[(k,row(k,rows[k])) for k in ('other_control','other_private')]
    for k,r in checked:print(k,*r)
