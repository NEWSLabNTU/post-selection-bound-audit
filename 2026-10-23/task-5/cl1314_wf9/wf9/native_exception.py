"""Unauthorised for live use. Reference callback for native.census_wf.
Only an authenticated, complete Wayformer native record may populate each trace.
No inference of identity from a cache miss or another architecture's skip.
"""
def matches(x,source_index,*,expected_build,original_rows):
    sid=x['sid']
    event=x['native_exception']
    if event is None or type(source_index) is not int:return False
    if not 0<=source_index<5867 or not expected_build:return False
    if original_rows.get((source_index,sid))!=event:return False
    return (event['model']=='Wayformer' and event['build']==expected_build
            and event['phase']=='dataset.process(dataset.preprocess(scene))'
            and event['exception_type']=='IndexError'
            and event['message']=='index 0 is out of bounds for axis 0 with size 0'
            and event['file']=='unitraj/datasets/common_utils.py'
            and event['line']==197 and event['function']=='<listcomp>'
            and 'find_true_segments' in event['original_stack'])
def eligibility(census,eligible,expected_ids,cached,*,build,traces):
    rows=list(eligible)
    ordered=list(expected_ids)
    cache=list(cached)
    if len(ordered)!=len(set(ordered)) or len(rows)!=len(ordered):
        raise ValueError('census identity')
    expected={(i,s) for i,s in enumerate(ordered) if rows[i]['native_exception'] is not None}
    if set(traces)!=expected or len(expected)>len(rows)//100 or len(set(cache))!=len(cache):
        raise ValueError('native roster')
    pos={s:i for i,s in enumerate(ordered)}
    passed,n=census(rows,ordered,cache,lambda x:matches(x,pos[x['sid']],expected_build=build,original_rows=traces))
    if n!=len(expected):
        raise ValueError('cache link')
    # Full byte order is distinct from persisted superset index and from
    # re-numbering the surviving windows. Never renumber a hole for #9/#10.
    lexical={s:i for i,s in enumerate(sorted(ordered,key=str.encode))}
    storage={s:i for i,s in enumerate(cache)}
    return tuple((i,pos[s],lexical[s],storage[s],s) for i,s in enumerate(passed))
