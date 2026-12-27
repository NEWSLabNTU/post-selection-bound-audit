"""Private, in-memory comparison adapter. Supply independently authenticated
raw bytes and digests only within approved scope. Never prints a key or row.
Retain build142.audit's scene checks, city coverage and eligible-window policy.
"""
import json
from hashlib import sha256
from split import compare241,sha

def need(ok,why):
    if not ok:
        raise ValueError(why)

def parse(raw,pin):
    def unique(pairs):
        need(len(dict(pairs))==len(pairs),'duplicate field')
        return dict(pairs)
    need(type(raw) is bytes and sha256(raw).hexdigest()==sha(pin),'source digest')
    return json.loads(raw.decode('utf8'),object_pairs_hook=unique)

def compare_sources(census,independent,observed,*,rows_bytes,safe_bytes,
                    rows_sha,safe_sha,identity_sha):
    rows=parse(rows_bytes,rows_sha)['rows']
    safe=parse(safe_bytes,safe_sha)
    need(type(rows) is list and type(safe) is list and rows and safe,'empty')
    projection=[]
    ids=set()
    by_key={}
    for row in rows:
        k=census.key(row['recording_id'],row['actual_anchor_timestamp_us'],'ego')
        sid=row['start_token']
        start=row['start_timestamp_us']
        need(k not in by_key and sid not in ids,'duplicate anchor')
        need(type(sid) is str and sid and all(x in '0123456789abcdef' for x in sid)
             and type(start) is int,'identity type')
        by_key[k]=(sid,start)
        ids.add(sid)
        projection.append([k,sid,start])
    raw=json.dumps(projection,ensure_ascii=False,separators=(',',':')).encode('utf8')
    need(sha256(raw).hexdigest()==sha(identity_sha),'independent identity')
    ref=[]
    for row in safe:
        need(set(row)=={'key','qualified'} and row['qualified'] is True,'qualification or fields')
        ref.append(row['key'])
    need(len(ref)==len(set(ref))==len(by_key) and set(ref)==set(by_key),'reference coverage')
    stats=compare241(census,independent,observed,ref)
    need(all((r['sid'],r['start'])==by_key[r['key']] for r in independent),'anchor mismatch')
    need(all(r['bits']==r['scene_bits'] and r['eligible'] is True and all(r['bits'])
             for r in observed),'scene or eligibility')
    return dict(stats,identity_sha256=identity_sha,
                source_rows_sha256=rows_sha,reference_sha256=safe_sha)
