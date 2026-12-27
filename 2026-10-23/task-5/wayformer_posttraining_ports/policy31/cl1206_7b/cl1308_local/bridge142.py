"""Static 142 integration. No CLI or data acquisition. Trusted inputs required.
Membership runs before build. Projection binding runs after project and before
approval of the private batch. Apply is a separate one-use CPU process.
"""
import csv,hashlib,io,json,re
from pathlib import PurePosixPath as Path

SELECTED='e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494'
REGISTRY='e4ff41a781f9d3ad0e2ba77015efad08e593f8c965fabfddb2ef39e63332ac6a'
ROOT='/tmp3/thsxw_wf/wf1206'
ORDER=('build','compare','project','s20261006','s20261007','s20261008')

def need(value):
    if not value:raise ValueError('hold 142')

def sha(raw):
    need(type(raw) is bytes)
    return hashlib.sha256(raw).hexdigest()

def table(raw):
    reader=csv.DictReader(io.StringIO(raw.decode('utf-8-sig'),newline=''),strict=True)
    need(reader.fieldnames and len(reader.fieldnames)==len(set(reader.fieldnames)))
    data=list(reader)
    need(data and all(None not in r and None not in r.values() for r in data))
    return data

def unique(items):
    out=dict(items)
    need(len(out)==len(items))
    return out

def parse(raw):
    return json.loads(raw,object_pairs_hook=unique)

def index(rows,field):
    need(len(rows)==243)
    out={r[field]:r for r in rows}
    need(len(out)==243 and all(type(k) is str and k.strip() for k in out))
    return out

def relative(spec,dbroot):
    p=Path(spec['path'])
    need(p.is_absolute() and str(p)==spec['path'] and '..' not in p.parts and p.suffix=='.db')
    need(re.fullmatch('[a-f0-9]{64}',spec['sha256']))
    return p.relative_to(dbroot).as_posix()

def membership(x,trust,parent):
    # Authenticated restricted snapshot. No access authority is inferred from a known SHA.
    need(trust.approved_membership_snapshot(x,SELECTED,REGISTRY) is True)
    need(sha(x.selected)==SELECTED and x.split and x.split==x.conversion['split'])
    need(x.inventory['selected_csv']['sha256']==SELECTED)
    need(sha(x.allow)==x.conversion['allowlist']['sha256'])
    need(sha(x.roster)==x.inventory['roster']['sha256'])
    need(x.inventory['converted_sdc_identity']=='ego' and x.inventory['root']==ROOT and x.inventory['recordings']==243)
    db=Path(x.conversion['dbroot'])
    need(db.is_absolute() and '..' not in db.parts and str(db)==x.conversion['dbroot'])
    selected=table(x.selected)
    members=table(x.allow)
    records=parse(x.roster)['recordings']
    byrec=index(selected,'recording_id')
    byday=index(selected,'vehicle_day')
    # The original registered projection over the approved source, with native spelling.
    # It may have the same source as the city table. Do not infer from filenames.
    days=index(trust.registered_structure(SELECTED,REGISTRY),'vehicle_day')
    need(days.keys()==byday.keys() and len({r['vehicle'] for r in days.values()})==27
         and len({r['date'] for r in days.values()})==86)
    need(index(records,'recording_id').keys()==byrec.keys())
    need(len({m['archive'] for m in members})==10)
    need(len(members)==2430 and len({m['member_path'] for m in members})==len(members))
    bypath={m['member_path']:m for m in members}
    cities=[];vehicles=[];normalized=[]
    for rec in records:
        rid=rec['recording_id']
        src=byrec[rid]
        day=src['vehicle_day']
        ref=days[day]
        need(src['split']==x.split and src['city']==ref['city'])
        need(all(type(rec[k]) is str and rec[k].strip() and rec[k]==ref[k]
                 for k in ('vehicle_day','city','vehicle','date')))
        cities.append(dict(recording_id=rid,vehicle_day=day,city=src['city']))
        vehicles.append(dict(recording_id=rid,vehicle_day=day,vehicle=ref['vehicle'],date=ref['date']))
        need(len(rec['shards'])==int(src['db_shards'])>0)
        checks=[]
        for spec in rec['shards']:
            rel=relative(spec,db)
            row=bypath[rel]
            need(row['recording_id']==rid and row['archive']==src['archive'] and row['split']==x.split)
            prefix='data/cache/%s/%s_'%(src['archive'],rid)
            need(re.fullmatch(re.escape(prefix)+r'\d+_\d+\.db',rel))
            need(trust.verified_db_member(x,src,row,spec) is True)
            checks.append(dict(member_path=rel,split=x.split))
        normalized.append(dict(rec,shards=checks))
    need(parent.roster(selected,normalized,cities,vehicles,members,x.split) is True)
    return selected,records,members

class Origin:
    """Local view of the verified snapshots for the existing metadata142 API."""
    def __init__(self,x,rows,records,allowed,windows,projection,keys):
        self.sha=sha(x.roster)
        self.split=x.split
        self.db=x.conversion['dbroot']
        self.refs=(rows,records,allowed,windows,projection,keys)
    def selected_pair_digest(self):
        return SELECTED
    def covers(self,digest,split,fields):
        return (digest,split,fields)==(self.sha,self.split,('vehicle_day','city','vehicle','date'))
    def relative_member(self,spec):
        return relative(spec,self.db)
    def verify_inputs(self,*args):
        return len(args)==len(self.refs) and all(a is b for a,b in zip(args,self.refs))

def batch(x,trust,mods,projection,common_raw,cache_raw):
    # Consume already verified snapshots in the authorized parent. No second data fetch.
    rows,records,allowed=membership(x,trust,mods.parent142)
    need(trust.verified_projection_chain(x,projection,common_raw,cache_raw) is True)
    need(sha(common_raw)==projection['common']['sha256'] and sha(cache_raw)==projection['cache_sha256'])
    common=parse(common_raw)
    cache=parse(cache_raw)
    windows=cache['windows']
    need(cache['bindings']['window_manifest_sha256']==sha(common_raw))
    need(common==[w['key'] for w in windows] and len(common)==projection['windows']>0)
    need(all(set(k)=={'recording_id','anchor_us','center_id'} and k['center_id']=='ego' for k in common))
    key=mods.census.key
    keys=[key(k['recording_id'],k['anchor_us'],k['center_id']) for k in common]
    need(len(set(keys))==len(keys))
    # Hash original common bytes. metadata142 compares canonical strings in original order.
    origin=Origin(x,rows,records,allowed,windows,projection,keys)
    return mods.metadata142.propose(rows,records,allowed,x.split,windows,projection,
                                   sha(x.roster),keys,key,origin)

def apply_once(control,session,mods):
    # No B declaration becomes an apply permit. Require independent item 13 and fit proof scope.
    need(control.verify_fixed_bootstrap_and_current_sources(session,mods) is True)
    need(mods.apply_session.phase is mods.phase and tuple(mods.phase.ORDER)==ORDER)
    need(control.separate_apply_and_archive_authority(session) is True)
    need(tuple(p['system'] for p in session.approved_fits)==(20261006,20261007,20261008))
    need(session.approved_pins['phase']=='apply' and session.approved_pins['attempt']==1)
    parent=mods.parent142.Single(control,session)
    mods.apply_session.once_from_verified_bootstrap(parent)
    raise RuntimeError('unexpected return')
