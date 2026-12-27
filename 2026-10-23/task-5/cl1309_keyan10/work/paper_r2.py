from context9 import *
r=R/'k31/r2'
r.mkdir()
src=identify('YK05').read_text('utf8').replace("out('k31/","out('k31/r2/")
src=src.replace('def connect(s):','''def connect(s):
    assert s.count("files=[__file__,")==1
    s=s.replace("files=[__file__,","import paper1309\\\\n    files=[__file__,paper1309.__file__,")
'''.replace('\\\\n','\\n'))
src=src.replace('need(callable(receive),"same-call paper recipient")','need(callable(receive),"same-call paper recipient")')
exec(compile(src,'<bind v2>','exec'))
assert 'paper1309.__file__' in b and 'paper1309.__file__' in d
out('k31/r2/paper1309.py',identify('YK01').read_text('utf8')+'''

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
''')
test=identify('YK06').read_text('utf8').replace("str(R/'k31')","str(R/'k31/r2')").replace("identify('YK00')","(r/'main_candidate_CL1309.py')").replace("out('k31/","out('k31/r2/").replace("        for section in a.groups:",'''        rec=p.PaperSummary("a"*64,model)
        refused(lambda:rec("b"*64,a))
        assert rec("a"*64,a) is True and rec.table is a and len(rec.rows)==len(a.groups)*8
        refused(lambda:rec("a"*64,a))
        for section in a.groups:''').replace('Live recipient and formal binding untested.', 'In-process recipient confirmed, pin mismatch and duplicate rejected. Final runtime unbound. Paper module included in code().')
exec(compile(test,'<test r2>','exec'))
