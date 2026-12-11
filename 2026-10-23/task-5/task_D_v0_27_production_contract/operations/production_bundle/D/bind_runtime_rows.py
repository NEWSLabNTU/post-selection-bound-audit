"""D timestamp binding only; same native 161 -> stride-2 81 frame rule as v0.7."""
import hashlib
import json
import sqlite3
from pathlib import Path
from bound_io import Rejected


def digest(value):
    return hashlib.sha256(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def bind_rows(source_rows,dbroot):
    groups={};out=[]
    for r in source_rows:groups.setdefault(r['member_path'],[]).append(r)
    for member,rows in groups.items():
        rel=Path(member);root=Path(dbroot).resolve()
        if rel.is_absolute() or '..' in rel.parts or rel.suffix!='.db':raise Rejected('unsafe registered DB member')
        db=(root/rel).resolve(strict=True)
        if root not in db.parents:raise Rejected('DB member outside registered root')
        con=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True);con.execute('PRAGMA query_only=ON')
        try:
            lidar=con.execute("SELECT token FROM lidar WHERE channel='MergedPointCloud'").fetchall()
            versions=con.execute('SELECT DISTINCT map_version FROM log').fetchall()
            if len(lidar)!=1 or len(versions)!=1 or not versions[0][0]:raise Rejected('ambiguous DB sensor/map')
            native=con.execute('SELECT token,timestamp FROM lidar_pc WHERE lidar_token=? ORDER BY timestamp,token',lidar[0]).fetchall()
        finally:con.close()
        lookup={(int(ts),bytes(tok).hex()):i for i,(tok,ts) in enumerate(native)}
        for r in rows:
            i=lookup[(int(r['actual_anchor_timestamp_us']),r['actual_anchor_token'])]
            window=native[i-40:i+121] if i>=40 else []
            if len(window)!=161:raise Rejected('registered native window incomplete')
            ts=[int(x[1]) for x in window];tokens=[bytes(x[0]).hex() for x in window]
            if digest(ts[::2])!=r['model_timestamps_sha256']:raise Rejected('SDK timestamp binding differs from A')
            out.append({**r,'actual_anchor_timestamp_us':int(r['actual_anchor_timestamp_us']),
              'start_token':tokens[0],'start_timestamp_us':ts[0],'end_timestamp_us':ts[-1],
              'map_version':versions[0][0],'expected_timestamps_sha256':digest(ts[::2]),
              'expected_tokens_sha256':digest(tokens[::2]),'eligible_vehicle_target_count':int(r['eligible_vehicle_target_count'])})
    keyed={(r['recording_id'],int(r['actual_anchor_timestamp_us'])):r for r in out}
    return [keyed[(r['recording_id'],int(r['actual_anchor_timestamp_us']))] for r in source_rows]
