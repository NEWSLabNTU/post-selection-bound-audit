"""r5 in-memory candidate. No DB, CSV or held-out data access. Use only after approval."""
def need(ok):
    if not ok:raise ValueError('metadata reconciliation failed')
def propose(rows,recordings,allowed,split,windows,projection,roster_sha,common_keys,key,verified_origin):
    # A single authoritative roster is enough if all four attributes really have approved provenance.
    need(verified_origin.covers(roster_sha,split,('vehicle_day','city','vehicle','date')) is True)
    need(verified_origin.selected_pair_digest()=='e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494')
    need(verified_origin.verify_inputs(rows,recordings,allowed,windows,projection,common_keys) is True)
    pairs={r['recording_id']:r['vehicle_day'] for r in rows}
    roster={r['recording_id']:r for r in recordings}
    need(len(set(pairs.values()))==len(pairs)==len(rows)==len(recordings)==len(roster)==243)
    need(set(pairs)==set(roster))
    refs=[]
    for rec,v in roster.items():
        need(v['shards'] and pairs[rec]==v['vehicle_day'])
        need(all(type(v[f]) is str and v[f].strip() for f in ('vehicle_day','vehicle','date','city')))
        # Use the paths checked relative to the already authorized DB root by convert142.
        refs.extend((rec,verified_origin.relative_member(s)) for s in v['shards'])
    need(len(set(p for _,p in refs))==len(refs)==len(allowed))
    need(sorted(refs)==sorted((a['recording_id'],a['member_path']) for a in allowed if a['split']==split))
    need(len(windows)==projection['windows']==len(common_keys)==len(set(common_keys)))
    meta=[]
    for w,ck in zip(windows,common_keys):
        k=w['key'];r=k['recording_id'];v=roster[r]
        need(key(r,k['anchor_us'],k['center_id'])==ck and v['vehicle_day']==w['vehicle_day'])
        need(len(w['candidate_ids'])==len(set(w['candidate_ids'])))
        meta.append(dict(key=ck,recording=r,day=pairs[r],city=v['city'],vehicle=v['vehicle'],
                         date=v['date'],excess=len(w['candidate_ids'])))
    return dict(schema='wf-apply-metadata-proposal-2',cache=projection['cache_sha256'],
                keys=projection['common']['sha256'],roster=roster_sha,rows=meta)
