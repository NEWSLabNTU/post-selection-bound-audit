"""P14 design estimates from already delivered synthetic resource observations; no run."""
from pathlib import Path
import datetime,hashlib,json,re
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
R.mkdir()
source=B/'REPORT_CL286_AMENDMENT_04_REVISION_07_FINAL_20261122.md'
text=source.read_text(encoding='utf-8');rows={}
for match in re.finditer(r'^\| (A1|B1|C1|CL168|baseline) \| completed \| ([\d.]+) \| (\d+) \| (\d+) \|$',text,re.M):
    name,seconds,rss,written=match.groups();rows[name]=dict(seconds=float(seconds),peak_rss_bytes=int(rss),written_bytes=int(written))
out=dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),source=str(source),source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),observations=rows,
         script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),kind='design estimates, not a launch or a new measurement')
if len(rows)==5:
    roles_seconds=3*rows['A1']['seconds']+6*(rows['B1']['seconds']+rows['C1']['seconds']+rows['CL168']['seconds'])
    prep_seconds=3*rows['baseline']['seconds']
    roles_bytes=3*rows['A1']['written_bytes']+6*(rows['B1']['written_bytes']+rows['C1']['written_bytes']+rows['CL168']['written_bytes'])
    out['estimates']=dict(one_full_sequence_seconds=roles_seconds,three_baselines_seconds=prep_seconds,
                          one_sequence_output_bytes_excluding_raw=roles_bytes,three_sequences_seconds_plus_one_baseline_generation=3*roles_seconds+prep_seconds,
                          three_sequences_output_bytes_excluding_raw=3*roles_bytes+3*rows['baseline']['written_bytes'],
                          raw_gains_bytes_formula='8 shares * sum_over_positive_windows(n_occ * L_w) * 8 bytes + offsets, IDs, ZIP headers, JSON; measured only after approval')
with (R/'P14_DESIGN_EVIDENCE.json').open('x',encoding='utf-8') as f:json.dump(out,f,indent=2)
print(json.dumps(out,indent=2))
assert len(rows)==5,'resource rows missing: stop, no guessed values'
