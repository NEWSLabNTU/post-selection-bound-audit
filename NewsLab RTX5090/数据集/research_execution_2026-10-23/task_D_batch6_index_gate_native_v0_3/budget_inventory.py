"""Finite audited inventory reader. No service calls, writes, or schema fallback."""
import hashlib,json,sqlite3
from pathlib import Path

class InventoryRejected(RuntimeError):pass

def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def read_database(path):
    path=Path(path)
    if not path.is_file() or path.is_symlink():raise InventoryRejected('missing/nonregular database: '+str(path))
    c=sqlite3.connect(path.resolve().as_uri()+'?mode=ro',uri=True);c.row_factory=sqlite3.Row
    try:
        c.execute('PRAGMA query_only=ON');c.execute('BEGIN')
        schema=[dict(r) for r in c.execute('SELECT type,name,sql FROM sqlite_master ORDER BY type,name')]
        names=sorted(r['name'] for r in schema if r['type']=='table')
        data={'schema':schema,'table_names':names}
        for t in ('metadata','reservations','artifacts','budgets'):
            if t in names:data[t]=[dict(r) for r in c.execute('SELECT * FROM '+t+' ORDER BY rowid')]
        if 'events' in names:data['event_count']=c.execute('SELECT COUNT(*) FROM events').fetchone()[0]
        return data
    except Exception as e:raise InventoryRejected(str(path)+': '+str(e)) from e
    finally:c.close()

def frozen_content(d):
    return {k:d.get(k) for k in ('schema','metadata','reservations','artifacts','budgets','event_count')}

def collect(entries, observed_paths, reader=read_database):
    """Each path has explicit evidence; copies have exact excluded row bindings."""
    expected={e['path'] for e in entries}
    if len(expected)!=len(entries):raise InventoryRejected('duplicate inventory path')
    if set(observed_paths)!=expected:
        raise InventoryRejected('inventory set mismatch: unknown='+repr(sorted(set(observed_paths)-expected))+' missing='+repr(sorted(expected-set(observed_paths))))
    reservations={};artifacts={};report=[]
    for e in entries:
        path=e['path'];kind=e['kind']
        if kind not in ('AUTHORITY','WORKING_COPY','SNAPSHOT','MUTATION_FIXTURE','NON_CAPACITY_CONTROL') or not e.get('evidence'):
            raise InventoryRejected('unknown authority/provenance: '+path)
        d=reader(path)
        if digest(d['schema'])!=e['schema_sha256']:raise InventoryRejected('schema mismatch: '+path)
        if kind!='NON_CAPACITY_CONTROL' and not {'reservations','artifacts','budgets','metadata','events'}<=set(d['table_names']):
            raise InventoryRejected('authoritative/copy ledger missing required schema: '+path)
        if kind in ('SNAPSHOT','MUTATION_FIXTURE','NON_CAPACITY_CONTROL'):
            if digest(frozen_content(d))!=e['frozen_content_sha256']:raise InventoryRejected('excluded evidence database changed: '+path)
            report.append({'path':path,'kind':kind,'included_unwritten':0,'reason':e['reason']});continue
        if digest(d['metadata'])!=e['metadata_sha256']:raise InventoryRejected('ledger config identity changed: '+path)
        excluded_r=e.get('excluded_reservations',{});excluded_a=e.get('excluded_artifacts',{})
        if not set(excluded_r)<={r['token'] for r in d['reservations']} or not set(excluded_a)<={a['artifact_id'] for a in d['artifacts']}:
            raise InventoryRejected('inherited baseline row disappeared: '+path)
        own=[]
        for r in d['reservations']:
            token=r['token']
            if token in excluded_r:
                if digest(r)!=excluded_r[token]:raise InventoryRejected('inherited reservation changed: '+path+':'+token)
                continue
            if token in reservations:raise InventoryRejected('unexplained duplicate authority token: '+path+':'+token)
            if not isinstance(r['reserved_bytes'],int) or not isinstance(r['actual_written_bytes'],int) or min(r['reserved_bytes'],r['actual_written_bytes'])<0:
                raise InventoryRejected('invalid reservation amounts: '+path+':'+token)
            if r['state'] in ('ACTIVE','HELD') and r['actual_written_bytes']>r['reserved_bytes']:
                raise InventoryRejected('negative unwritten commitment: '+path+':'+token)
            reservations[token]=r
            if r['state'] in ('ACTIVE','HELD'):own.append({'token':token,'stage':r['stage'],'state':r['state'],'reserved':r['reserved_bytes'],'actual':r['actual_written_bytes'],'unwritten':r['reserved_bytes']-r['actual_written_bytes']})
        for a in d['artifacts']:
            aid=a['artifact_id']
            if aid in excluded_a:
                if digest(a)!=excluded_a[aid]:raise InventoryRejected('inherited/injected artifact changed: '+path+':'+aid)
                continue
            if aid in artifacts:raise InventoryRejected('unexplained duplicate authority artifact: '+path+':'+aid)
            artifacts[aid]=a
        report.append({'path':path,'kind':kind,'included_unwritten':sum(r['unwritten'] for r in own),'unsettled':own,'inherited_reservations_excluded':len(excluded_r),'inherited_or_injected_artifacts_excluded':len(excluded_a),'reason':e['reason']})
    return {'reservations':list(reservations.values()),'artifacts':list(artifacts.values()),'inventory':report,
      'unwritten':sum(r['reserved_bytes']-r['actual_written_bytes'] for r in reservations.values() if r['state'] in ('ACTIVE','HELD'))}
