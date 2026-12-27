"""Protected, independent DB census. Never consumes builder rows, its scenes or H5."""
import bisect, hashlib, json, math, sqlite3
from collections import defaultdict,Counter
from pathlib import Path
from contextlib import closing

def require(condition):
    if not condition:
        raise ValueError('identity or scope')

def key(rec, us, center):
    require(type(rec) is str and rec and type(us) is int and type(center) is str and center)
    return json.dumps([rec,us,center],ensure_ascii=False,separators=(',',':'))

def shard(path):
    with closing(sqlite3.connect(path.as_uri()+'?mode=ro&immutable=1',uri=True)) as con:
        con.execute('PRAGMA query_only=ON')
        ((lidar,),)=con.execute("SELECT token FROM lidar WHERE channel='MergedPointCloud'").fetchall()
        return con.execute("""SELECT p.timestamp,p.token,p.scene_token,e.timestamp,
            e.x,e.y,e.z,e.qw,e.qx,e.qy,e.qz FROM lidar_pc p
            LEFT JOIN ego_pose e ON e.token=p.ego_pose_token
            WHERE p.lidar_token=? ORDER BY p.timestamp,p.token""",(lidar,)).fetchall()

def valid(row):
    return int(row[3] is not None and all(v is not None and math.isfinite(v) for v in row[4:])
               and sum(v*v for v in row[7:])>0)

def candidates(rec, sources, center):
    occurrences=defaultdict(list)
    for name,rows in sources:
        for j,r in enumerate(rows):
            occurrences[r[0]].append((name,rows,j))
    times=sorted(occurrences)
    if not times:return []
    chosen={}
    step=15000000
    for nominal in range(((times[0]+step-1)//step)*step,times[-1]+1,step):
        k=bisect.bisect_left(times,nominal)
        t=min(times[max(0,k-1):k+1],key=lambda x:(abs(x-nominal),x))
        if abs(t-nominal)>25000:continue
        joint=[]
        for name,rows,i in occurrences[t]:
            if i<40 or i+120>=len(rows):continue
            a=rows[i-40:i+121]
            if any(not 25000<=v[0]-u[0]<=75000 for u,v in zip(a,a[1:])):continue
            b=a[:101:2]
            mask=[valid(v) for v in b]
            if not all(mask):continue
            sig=([r[:3] for r in a],[r[3:] for r in b])
            joint.append(((name.encode(),(a[40][2] or b'').hex(),a[40][1].hex()),sig,a[0][1].hex(),a[0][0],mask[21:]))
        if joint:
            require(all(x[1]==joint[0][1] for x in joint))
            _,_,sid,start,bits=min(joint,key=lambda x:x[0])
            chosen[t]=dict(key=key(rec,t,center),sid=sid,start=start,bits=bits)
    a=[chosen[t] for t in sorted(chosen)]
    return a if len(a)<=20 else [a[((2*i+1)*len(a))//40] for i in range(20)]

def enumerate_db(roster,center,verified_file):
    ids=[r['recording_id'] for r in roster]
    days=[r['vehicle_day'] for r in roster]
    require(len(set(ids))==len(ids)==len(set(days))==243)
    visited=set()
    expected=[]
    for rec in sorted(roster,key=lambda r:r['recording_id'].encode()):
        sources=[]
        for spec in rec['shards']:
            path=verified_file(spec)
            require(path.suffix=='.db' and path not in visited)
            visited.add(path)
            sources.append((str(path),shard(path)))
        require(sources)
        expected.extend(candidates(rec['recording_id'],sources,center))
    return expected

def compare(left,right):
    """No set/dict collapse before duplicate counts. Both sides stay private."""
    def index(rows):
        out=defaultdict(list)
        for row in rows:
            k=row['key']
            require(key(*json.loads(k))==k)
            bits=row['bits']
            require(type(bits) is list and len(bits)==30 and all(type(b) is int and b in (0,1) for b in bits))
            out[k].append(row)
        return out
    a,b=index(left),index(right)
    stats=dict(expected=len(left),built=len(right),
               duplicate_expected=sum(len(v)-1 for v in a.values()),
               duplicate_built=sum(len(v)-1 for v in b.values()),
               expected_only=len(a.keys()-b.keys()),built_only=len(b.keys()-a.keys()),
               identity_mismatch=0,bits_checked=0,bit_differences=0)
    for k in a.keys()&b.keys():
        if len(a[k])!=1 or len(b[k])!=1:continue
        x,y=a[k][0],b[k][0]
        stats['identity_mismatch']+=int((x['sid'],x['start'])!=(y['sid'],y['start']))
        stats['bit_differences']+=sum(m!=n for m,n in zip(x['bits'],y['bits']))
        stats['bits_checked']+=30
    faults=('duplicate_expected','duplicate_built','expected_only','built_only','identity_mismatch','bit_differences')
    stats['pass']=bool(left) and not any(stats[k] for k in faults) and stats['bits_checked']==30*len(left)==30*len(right)
    return stats

def coverage(roster,build,observed):
    byid={r['recording_id']:r for r in roster}
    require(len(build)==len(byid)==243 and Counter(x['recording_id'] for x in build)==Counter(byid.keys()))
    result={}
    for city in sorted({r['city'] for r in roster}):
        ids={k for k,r in byid.items() if r['city']==city}
        group=[x for x in build if x['recording_id'] in ids]
        failures=[x['reason'] for x in group if x['status']!='PASS']
        rows=[x for x in observed if json.loads(x['key'])[0] in ids]
        ok=[x for x in rows if all(x['bits'])]
        active={byid[json.loads(x['key'])[0]]['vehicle_day'] for x in ok}
        result[city]=dict(requested=len(ids),built=len(group)-len(failures),failed=len(failures),
            reasons=dict(Counter(failures)),candidate=len(rows),partial=len(rows)-len(ok),
            qualified=len(ok),replaceable=sum(x['N']>31 for x in ok),
            active_days=len(active),no_eval_days=len(ids)-len(active))
    return result
