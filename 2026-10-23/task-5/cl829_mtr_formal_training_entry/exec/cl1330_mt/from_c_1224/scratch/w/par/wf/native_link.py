"""First-read metadata adapter. No lookup, reopening or authorization.
Called only on the authorized parent’s already authenticated in-memory projection.
Caller verifies actual release, access, roots, CLI and original receipt before use.
"""
from hashlib import sha256
import json
from .receipts import need

RECEIPT='7f8a85ef180ac5dd356d5bfae7390af2846a62f826a46cef043c407d4196ada5'
RUN='WF9-CL1314-a01'

def decode(data,pin):
    need(type(data) is bytes and sha256(data).hexdigest()==pin)
    return json.loads(data)

def bind(exceptions,receipt,stage,identity,expected,start,end,index,verified):
    r=decode(receipt,RECEIPT)
    c=r['complete']
    need(c['run']==RUN and r['downstream_release'] is False)
    need(c['exceptions']==c['count']==9 and c['scoring_reads']==0)
    need(r['child_wait']['pid']==c['pid'] and r['child_wait']['rc']==r['outer_wait']==r['ssh']['rc']==0)
    need(tuple(expected)==tuple(sorted(expected)))
    a=decode(start,c['start'])
    b=decode(end,c['end'])
    z=decode(index,c['evidence'])
    need(a['run']==b['run']==z['run']==RUN and a['pid']==b['pid']==c['pid'])
    need(a['build']==c['build'] and b['start']==z['start']==c['start'])
    need(b['inner_complete'] is True and b['reason'] is None and not b['unresolved'])
    need(b['verified']==z['rows'] and b['evidence']==c['evidence'])
    need(b['attempted']==b['returned']==b['completed_in_checker']==len(expected)==9)
    need(b['scoring_reads']==0 and len(verified)==len(b['verified'])==len(a['files'])==9)
    need(len(stage)==len(identity)==5867 and len(set(expected))==9)
    traces={}
    for j,(i,sid) in enumerate(expected):
        e=decode(verified[j],z['rows'][j])
        need(e['start']==c['start'] and type(i) is int and 0<=i<len(stage))
        need(i==a['files'][j]['index']==e['superset_index']==stage[i]['superset_index'])
        need(sid==stage[i]['scenario_id']==e['sid'])
        event=e['event']
        traces[i,sid]=event
        need(exceptions.matches(dict(sid=sid,native_exception=event),i,
             expected_build=c['build'],original_rows=traces) is True)
    out=[]
    for i,(s,v) in enumerate(zip(stage,identity)):
        need(s['superset_index']==v['superset_index']==i and s['scenario_id']==v['sid'])
        need(s['sdc_id']==v['source_sdc'])
        need(set(v)=={'sid','source_sdc','superset_index','anchor'} and v['anchor']==20)
        out.append(dict(v,native_exception=traces.get((i,v['sid']))))
    return dict(stage=stage,identity=out,build=c['build'],traces=traces)
