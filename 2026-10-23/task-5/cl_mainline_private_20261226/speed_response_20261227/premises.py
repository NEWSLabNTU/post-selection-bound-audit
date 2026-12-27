from pathlib import Path
from hashlib import sha256
f=["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX02_BASE_VS_S.md","cl_mainline_coord_resume_20261226/takeover/REVIEW_SPEED_SEGMENTS_20261227.md","cl_mainline_threeway_20261226/JUDGEMENT_CODEX_RULING_ACL_ROUTE_SPEED_20261226.md","cl_mainline_threeway_20261226/PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md","cl_mainline_threeway_20261226/PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md","cl_mainline_threeway_20261226/NOTE_TO_COORDINATOR_MTR_SPEED_SEGMENTS_20261227.md"]
for i,p in enumerate(f,19):
    x=Path(p);claims=[]
    for cp in sorted(x.parent.glob('CLAIMS_'+x.stem+'*.txt')):
        suffix=cp.stem[len('CLAIMS_'+x.stem):]
        if suffix and not suffix.lstrip('_').isdigit():continue
        ls=cp.read_text(encoding='utf-8-sig').strip().splitlines()
        if ls[-1]=='RESULT: PASS':claims.append((ls[1].split()[-1],cp.name))
    if not claims:print('stop, no passing adjacent receipt',x);raise SystemExit(1)
    val=sha256(x.read_bytes()).hexdigest()
    print(i,'observed',val,'required matching PASS',claims)
    if val not in [k[0] for k in claims]: raise SystemExit(2)
    if i in [22,23]:
        expect={22:'1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82',23:'ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62'}[i]
        if val!=expect:raise SystemExit(3)
print('RESULT: PASS')