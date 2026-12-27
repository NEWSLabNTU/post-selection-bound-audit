from pathlib import Path
import hashlib,datetime,itertools,re
from datetime import timedelta,timezone
tz=timezone(timedelta(hours=8))
src=Path('cl131_post_seed2_tools/phase_b/ssh_log/12741_10.4.42.241/stdout.txt')
with src.open('rb') as f:ln=next(itertools.islice(f,9,10)).decode('utf-8-sig')
obs=re.search(r'label opened (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d[+]\d{4})',ln)
expected='2026-12-26T20:32:27+0800'
print('Only local public #12741 line 10 time field observed',obs.group(1) if obs else None,'expected',expected)
assert obs and obs.group(1)==expected
t=datetime.datetime.strptime(obs.group(1),'%Y-%m-%dT%H:%M:%S%z')
for nm,pin in [["cl_mainline_private_20261226/ROUTE_AND_SPEED_20261226.md","9017e11b90a6eeb7fb8d5ef0b1e404c081a43455b53376532bd8d2c5d219e47c"],["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_RULING_ACL_ROUTE_SPEED_20261226.md","30a3f3e1527f4b30f1d39a9911660ac062d18593d1c537671b73c09ffdb47414"]]:
    file=Path(nm)
    digest=hashlib.sha256(file.read_bytes()).hexdigest()
    print(file.name,'observed',digest,'expected',pin)
    assert digest==pin
    print('mtime as local diagnostic',datetime.datetime.fromtimestamp(file.stat().st_mtime,tz))
a=Path('cl_mainline_private_20261226/ROUTE_AND_SPEED_20261226.md').read_text(encoding='utf-8-sig').splitlines()
b=Path('cl_mainline_threeway_20261226/JUDGEMENT_CODEX_RULING_ACL_ROUTE_SPEED_20261226.md').read_text(encoding='utf-8-sig').splitlines()
for tag,ln,token in [('middle',a[16],'v3–v6'),('high',a[17],'v7–v9'),('secondary memo',b[70],'等 MTR 上看'),('memo SHA',b[99],'9017e11b90a6eeb7fb8d5ef0b1e404c081a43455b53376532bd8d2c5d219e47c')]:
    print(tag,'observed membership',token in ln,'expected True')
    assert token in ln
print('Local account of history only; no external attestation.')