from pathlib import Path
import base64
w=Path(__file__).parent
s=(w/'readback_118.py').read_text()
s=s.replace("observed=ranked_track_ids(s,r['sdc_id']);assert observed==expected_ids==r['roster']+r['outside']", "observed=ranked_track_ids(s,r['sdc_id']);assert observed==expected_ids==r['roster']+r['outside']\n    anchor=s.tracks[s.sdc_track_index].states[20]\n    assert r['pose']==[anchor.center_x,anchor.center_y,anchor.heading]")
(w/'readback_118_r2.py').write_text(s)
(w/'records/readback_r2_reason.txt').write_text('Before the first full 118 readback, add direct equality between table pose and native raw20 SDC x/y/heading. Existing key, roster, payload digest, map, signal, history-length and count comparisons are unchanged. Original script retained, not run.\n')
sh=(w/'full_readback_118.sh').read_text().replace('readback_118.py','readback_118_r2.py')
stage="python3 -B - <<'STAGE_PY'\nfrom pathlib import Path\nimport base64\nwith Path('/home/thsxw/ndpnet_densetnt_evalprep_20261203/readback_118_r2.py').open('xb') as f:f.write(base64.b64decode("+repr(base64.b64encode(s.encode()).decode())+"))\nSTAGE_PY\n"
sh=sh.replace('cd "$R"\n','cd "$R"\n'+stage)
(w/'full_readback_118_r2.sh').write_text(sh)
