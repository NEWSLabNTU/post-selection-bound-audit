"""Private in-process adapters for already accepted aggregates. No IO or release.
Call after sealing the primary table and before destroying its objects. Never
re-enter an experiment on failure. A missing supplement leaves empty columns.
"""
import paper23 as p

def wf(core, supplement):
    # Output.retain_core_once -> original ordered rows, then accept_aggregates_once.
    rows, gates, _ = core
    ok = tuple(s for s in p.SEEDS if gates[s]['pass'])
    cells = [(tuple(r[3]), r[5]) for r in rows
             if tuple(r[:3]) == ('WF','F0-36','mm') and r[4] == 'W2']
    p.require(len(cells)==len(dict(cells)))
    p.require(tuple(k[0] for k,_ in cells if len(k)==1)==ok)
    side = None if supplement is None else supplement.get('gain21_tables')
    return p.tsv(p.project('WF36',side,dict(cells)))

def plan(line,registered,approved):
    # Original registered contrasts in mm, individual systems before average.
    d = registered['S-N6']
    if line=='WF-plan':
        import paper_wn
        return paper_wn.table(d,approved)
    p.require(line in ('Q6','MTR-plan'))
    keys=[(s,) for s in p.SEEDS]+[p.SEEDS]
    side=approved.get('gain21_tables' if line=='Q6' else 'gain23')
    points=[d[k]['point'] for k in [*(str(s) for s in p.SEEDS),'average']]
    if any(x is None for x in points):
        p.require(side is None)
        return p.tsv([p.LINES[line]+(str(k[0]) if len(k)==1 else 'mean',v)+(None,)*9
                      for k,v in zip(keys,points)])
    return p.tsv(p.project(line,side,dict(zip(keys,points))))

def mtr_f(original_w2_mm, side):
    # Caller supplies the ordered passing seeds and any original combined point.
    return p.tsv(p.project('MTR-F',side,original_w2_mm))

def ndp_finish(runtime,receiver):
    # Final receiver argument of same.k31, using its existing PaperSummary.
    sink=runtime.paper_summary
    p.require(sink.model==receiver.model=='NDPNet' and sink.pin==receiver.pin)
    p.require(sink.table is None and sink.rows is None and not receiver.used)
    def finish(model,passed,rows):
        p.require(runtime.paper_summary is sink)
        p.require(model==sink.model=='NDPNet' and rows is sink.rows and passed==sink.table.passing)
        return receiver.ndp(sink)
    return finish

def t1_table(receiver):
    # Dense link18.read uses receiver directly as recipient. NDP uses ndp_finish.
    p.require(receiver.used and receiver.side is not None)
    return p.tsv(receiver.side)
