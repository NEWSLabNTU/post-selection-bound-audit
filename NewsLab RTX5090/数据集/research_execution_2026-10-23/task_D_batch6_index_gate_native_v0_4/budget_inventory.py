"""Role first. Live WAL-aware reads; excluded frozen evidence is byte-hashed only."""
import hashlib,json,sqlite3
from pathlib import Path
from frozen_bindings import sha

class InventoryRejected(RuntimeError): pass

LIVE=('AUTHORITY','WORKING_COPY')
FROZEN=('SNAPSHOT','MUTATION_FIXTURE','NON_CAPACITY_CONTROL')

def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def read_database(path):
    """Live authorities/work copies: read a consistent transaction INCLUDING WAL."""
    path=Path(path)
    if not path.is_file() or path.is_symlink(): raise InventoryRejected('missing/nonregular database: '+str(path))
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
    except Exception as exc: raise InventoryRejected(str(path)+': '+str(exc)) from exc
    finally:c.close()

def frozen_content(d):
    return {k:d.get(k) for k in ('schema','metadata','reservations','artifacts','budgets','event_count')}

def policy_gaps(entries):
    gaps=[]
    for e in entries:
        if e.get('kind') not in LIVE+FROZEN or not e.get('evidence'):
            gaps.append({'path':e['path'],'missing':'known role and provenance'})
        elif e['kind'] in FROZEN:
            b=e.get('frozen_binding',{})
            if not (isinstance(b.get('main_sha256'),str) and len(b['main_sha256'])==64 and b.get('evidence')):
                gaps.append({'path':e['path'],'kind':e['kind'],'missing':'registered main-file SHA and provenance (canonical row digest is not a file SHA)'})
    return gaps

def collect(entries, observed_paths, reader=read_database):
    expected={e['path'] for e in entries}
    if len(expected)!=len(entries): raise InventoryRejected('duplicate inventory path')
    if len(set(observed_paths))!=len(observed_paths) or set(observed_paths)!=expected:
        raise InventoryRejected('inventory set mismatch: unknown='+repr(sorted(set(observed_paths)-expected))+' missing='+repr(sorted(expected-set(observed_paths))))
    gaps=policy_gaps(entries)
    if gaps: raise InventoryRejected('missing role/read bindings BEFORE opening SQLite: '+repr(gaps))
    reservations={};artifacts={};report=[];live_paths=set()
    for e in entries:
        path=e['path'];kind=e['kind']
        if kind in FROZEN:
            # Intentionally no SQLite connection, no interpretation of stale WAL/SHM.
            p=Path(path)
            if not p.is_file() or p.is_symlink() or sha(p)!=e['frozen_binding']['main_sha256']:
                raise InventoryRejected('frozen main-file binding changed: '+path)
            report.append({'path':path,'kind':kind,'read_mode':'FILE_HASH_ONLY_NO_SQLITE',
              'main_sha256':e['frozen_binding']['main_sha256'],'included_unwritten':0,'reason':e['reason']})
            continue
        real=str(Path(path).resolve())
        if real in live_paths: raise InventoryRejected('duplicate live path alias: '+path)
        live_paths.add(real)
        d=reader(path)
        if digest(d['schema'])!=e['schema_sha256']:raise InventoryRejected('schema mismatch: '+path)
        if not {'reservations','artifacts','budgets','metadata','events'}<=set(d['table_names']):
            raise InventoryRejected('authoritative/work ledger missing required schema: '+path)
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
            if type(r['reserved_bytes']) is not int or type(r['actual_written_bytes']) is not int or min(r['reserved_bytes'],r['actual_written_bytes'])<0:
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
        report.append({'path':path,'kind':kind,'read_mode':'mode=ro; query_only; BEGIN (WAL visible)',
          'included_unwritten':sum(r['unwritten'] for r in own),'unsettled':own,
          'inherited_reservations_excluded':len(excluded_r),'inherited_or_injected_artifacts_excluded':len(excluded_a),'reason':e['reason']})
    return {'reservations':list(reservations.values()),'artifacts':list(artifacts.values()),'inventory':report,
      'unwritten':sum(r['reserved_bytes']-r['actual_written_bytes'] for r in reservations.values() if r['state'] in ('ACTIVE','HELD'))}
