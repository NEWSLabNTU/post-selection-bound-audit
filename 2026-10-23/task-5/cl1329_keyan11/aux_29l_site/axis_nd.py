"""In-domain only. Unicode code point order, no case or numeric conversion."""
import hashlib,json
def need(ok,msg):
    if not ok:raise ValueError(msg)
def ordered_sha(keys):
    raw=json.dumps(keys,ensure_ascii=True,separators=(',',':')).encode('ascii')+b'\n'
    return hashlib.sha256(raw).hexdigest()
def sorted_axis(keys):
    need(type(keys) is tuple and keys and all(type(k) is str and k for k in keys),'keys')
    need(len(set(keys))==len(keys),'unique')
    return tuple(sorted(keys))
def restore(local_keys,record):
    ordered=sorted_axis(local_keys)
    need(type(record) is dict and set(record)=={'scheme','ordered_sha','rank'}
         and record['scheme']=='nd-key-rank-v1','axis-record')
    rank=record['rank']
    need(type(rank) is list and all(type(j) is int for j in rank) and
         sorted(rank)==list(range(len(ordered))),'permutation')
    keys=tuple(ordered[j] for j in rank)
    need(ordered_sha(keys)==record['ordered_sha'],'axis-hash')
    return keys
def issue(order):
    ordered=sorted_axis(order.keys)
    rank={key:j for j,key in enumerate(ordered)}
    need(ordered_sha(order.keys)==order.order_ref,'source-axis')
    record={'scheme':'nd-key-rank-v1','ordered_sha':order.order_ref,
            'rank':[rank[k] for k in order.keys]}
    need(restore(ordered,record)==order.keys,'round-trip')
    return record
