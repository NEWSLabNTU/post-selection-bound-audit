"""Exercise isolated SQLite source enumeration and prior-key serialization.
No external data paths. Only freshly generated sources are admissible."""
import csv, json, sqlite3, sys, importlib.util, copy
from pathlib import Path
from hashlib import sha256

base=Path(__file__).resolve().parent
sys.path[:0]=[str(base),str(base.parent)]
from keys241 import compare_sources
from receive import write_once,encode,digest as H,require as need

def module(name,path,h):
    need(H(path.read_bytes())==h,'source')
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def main(folder):
    census=module('census',base/'run01/modules/census.py',
        '234fa360f038d179edc3db52f9e777ad5d40bfa3bb1b17ebd4fcbd508ed58635')
    ab=module('anchor_keys_v1',base.parents[5]/'cl965_heldout7b_apply_entry/exec2/anchor_keys_v1.py',
        '4f8ba77c4cf30c066eadf61521e67a4c8163e0f5a51079e4363d0a6efac9b42e')
    roster,rows,safe,built,identity,files=[],[],[],[],[],{}
    for j in range(243):
        rec='SYNTH_測試_'+str(j).zfill(3)
        path=folder/(str(j)+'.db')
        need(not path.exists(),'root')
        db=sqlite3.connect(str(path))
        try:
            db.executescript("""CREATE TABLE lidar(channel,token);
            INSERT INTO lidar VALUES('MergedPointCloud',1);
            CREATE TABLE lidar_pc(timestamp,token,scene_token,ego_pose_token,lidar_token);
            CREATE TABLE ego_pose(token,timestamp,x,y,z,qw,qx,qy,qz);""")
            db.executemany('INSERT INTO lidar_pc VALUES(?,?,?,?,1)',
                    [(13000000+i*50000,bytes([j,i]),b'scene',i) for i in range(161)])
            db.executemany('INSERT INTO ego_pose VALUES(?,?,1,0,0,1,0,0,0)',
                    [(i,13000000+i*50000) for i in range(161)])
            db.commit()
        finally:
            db.close()
        files[j]=(path,H(path.read_bytes()))
        roster.append(dict(recording_id=rec,vehicle_day='TEST_DAY_'+str(j),shards=[j]))
        k=ab.key(rec,15000000,'ego')
        sid=bytes([j,0]).hex()
        identity.append([k,sid,13000000])
        rows.append(dict(recording_id=rec,actual_anchor_timestamp_us=15000000,
                         start_token=sid,start_timestamp_us=13000000))
        safe.append(dict(key=k,qualified=True))
        built.append(dict(key=k,sid=sid,start=13000000,bits=[1]*30,scene_bits=[1]*30,eligible=True))
    def verify(j):
        path,h=files[j]
        need(path.resolve().parent==folder and H(path.read_bytes())==h,'shard')
        return path
    independent=census.enumerate_db(roster[::-1],'ego',verify)
    def params(rows,safe):
        a,b=encode(dict(rows=rows)),encode(safe)
        return dict(rows_bytes=a,safe_bytes=b,rows_sha=H(a),safe_sha=H(b),
                    identity_sha=H(json.dumps(identity,ensure_ascii=False,separators=(',',':')).encode()))
    def check(want=independent,got=built,**kw):
        return compare_sources(census,want,got[::-1],**kw)
    args=params(rows,safe)
    stats=check(**args)
    need(stats['bits_checked']==7290 and stats['pass'],'positive')
    errors={}
    def reject(name,fn,why):
        try: fn()
        except ValueError as e:
            need(str(e)==why,name)
            errors[name]=str(e)
        else: raise AssertionError(name)
    reject('identity_order',lambda:check(**params(rows[::-1],safe)),'independent identity')
    reject('stale_safe_sha',lambda:check(**dict(args,safe_bytes=args['safe_bytes']+b' ')),'source digest')
    reject('missing',lambda:check(**params(rows,safe[:-1])),'reference coverage')
    reject('duplicate',lambda:check(**params(rows,safe+[safe[-1]])),'reference coverage')
    reject('qualification',lambda:check(**params(rows,[dict(safe[0],qualified=False)]+safe[1:])),'qualification or fields')
    reject('wrong_last_bit',lambda:check(got=built[:-1]+[dict(built[-1],bits=[1]*29+[0])],**args),'split identity mismatch')
    reject('wrong_scene',lambda:check(got=built[:-1]+[dict(built[-1],scene_bits=[0]+[1]*29)],**args),'scene or eligibility')
    reject('false_agreement',lambda:check(want=independent[:-1]+[dict(independent[-1],start=1)],
           got=built[:-1]+[dict(built[-1],start=1)],**args),'anchor mismatch')
    result=dict(scope='MOCK_SQLITE_ONLY',stats=stats,refused=errors,shards=len(files),
                generated_sha=H(encode([v[1] for v in files.values()])))
    write_once(folder/'keys.json',encode(result))
    print(json.dumps(result))

if __name__=='__main__':
    need(len(sys.argv)==1,'no arguments')
    folder=base/'keys01'
    folder.mkdir()
    main(folder)
