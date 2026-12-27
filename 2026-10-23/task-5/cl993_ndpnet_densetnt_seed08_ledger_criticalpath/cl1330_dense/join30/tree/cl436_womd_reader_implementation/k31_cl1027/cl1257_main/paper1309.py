"""Internal paper table, executed once inside the authorized K31 joint call.
No data loader, file output, publication authorization or new resampling.
Only the registered three-completed-seed path is covered.
"""
from math import isfinite
from typing import NamedTuple

SEEDS=(20261006,20261007,20261008)
COLUMNS=(('B','C_eval'),('W3','W3'),('W4','W4'),('N6_S0','N6'),
         ('W2','W2'),('W1','W1'),('S_S0','S'),('B_minus_W3','C_eval_minus_C_train'))

class Cell(NamedTuple):
    field:str
    point:object
    a95:object
    undefined:object
    state:object
    availability:str

class Group(NamedTuple):
    group:str
    members:tuple
    values:tuple

class Table(NamedTuple):
    model:str
    label:str
    passing:tuple
    view:str
    units:str
    delta_mm:object
    groups:tuple

def require(v):
    if not v:raise ValueError('incomplete K31 paper handoff')

def cell(key,item,pooled):
    if item is None:
        require(key in ('W3','B_minus_W3'))
        return Cell(key,None,None,None,None,'training unavailable')
    point=float(item['point'])
    require(isfinite(point))
    bad=item['undefined']
    require(type(bad) is int and bad>=0)
    ci=item['A95']
    if bad:
        require(ci is None)
    else:
        ci=tuple(map(float,ci))
        require(len(ci)==2 and all(map(isfinite,ci)) and ci[0]<=ci[1])
    graded=pooled and not bad and key in ('W1','W2','W3','W4')
    state=item.get('state')
    require(state in ('A','B','C','D','E') if graded else state is None)
    return Cell(key,point,ci,bad,state,'interval unavailable' if bad else 'available')

def build(j,private):
    require(j['model'] in ('NDPNet','DenseTNT') and len(j['gates'])==3)
    passing=tuple(s for s,g in zip(SEEDS,j['gates']) if g['pass'])
    n=len(passing)
    require(tuple(j['passing'])==passing and j['n_passing']==n)
    require(set(j['per_seed'])=={str(s) for s in passing} and set(private['per'])==set(passing))
    require((private['joint'] is not None)==(n>=2))
    require(j['status']==('archive only' if not n else 'seed only' if n==1 else 'joint'))
    groups=[]
    def group(tag,members,data,source):
        require(set(data)=={original for _,original in COLUMNS})
        require((data['W3'] is None)==(data['C_eval_minus_C_train'] is None))
        for _,key in COLUMNS:
            if key=='C_eval_minus_C_train':continue
            if data[key] is None:require(key=='W3' and source[key]=={'status':'pending'})
            else:require(data[key]==source[key])
        values=tuple(cell(k,data[v],tag=='joint') for k,v in COLUMNS)
        return Group(tag,members,values)
    for s in passing:
        groups.append(group('seed',(s,),private['per'][s],j['per_seed'][str(s)]['views']['F0-29']))
    delta=None
    if n>=2:
        delta=float(j['delta_mm'])
        require(isfinite(delta) and delta>=0)
        groups.append(group('joint',passing,private['joint'],j['views']['F0-29']))
    return Table(j['model'],j['label'],passing,'F0-29','mm',delta,tuple(groups))


class PaperSummary:
    """Bind runtime.paper_summary to one instance before opening this model.
    The enclosing authorized process owns table and rows until its normal teardown.
    No label access, output sink, second scoring call or registry of its own.
    """
    def __init__(self,expected_pin,model):
        require(model in ('DenseTNT','NDPNet'))
        require(type(expected_pin) is str and len(expected_pin)==64)
        self.pin,self.model=expected_pin,model
        self.table=self.rows=None

    def __call__(self,pin,table):
        require(self.table is None and pin==self.pin)
        require(isinstance(table,Table) and table.model==self.model)
        require(table.view=='F0-29' and table.units=='mm')
        expected=[('seed',(s,)) for s in table.passing]
        if len(table.passing)>=2:expected.append(('joint',table.passing))
        require(expected==[(g.group,g.members) for g in table.groups])
        rows=[]
        for g in table.groups:
            require(tuple(v.field for v in g.values)==tuple(k for k,_ in COLUMNS))
            for v in g.values:
                rows.append((table.model,table.label,table.view,table.units,g.group,g.members,
                             table.delta_mm if g.group=='joint' else None,*v))
        self.table,self.rows=table,tuple(rows)
        return True
