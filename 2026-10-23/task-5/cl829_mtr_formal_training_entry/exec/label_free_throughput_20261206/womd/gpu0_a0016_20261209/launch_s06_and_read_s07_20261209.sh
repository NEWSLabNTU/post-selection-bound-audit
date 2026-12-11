bash -s <<'S07_STATUS'
set -u
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
/usr/bin/python3 -I -S -B - <<'CL829_POLL'
import json,time
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241');work=root/'f704';control=root/'nas_s07_a0004'
seed=20261007;nxt=20261008;prev=20261006;attempt='cl829-mtr-womd-s20261007-a0004'
def read(p):
    try:return json.loads(p.read_bytes()) if p.is_file() else None
    except Exception as e:return {'unreadable':repr(e)}
def alive(r):
    if not r or 'pid' not in r or 'start_ticks' not in r:return None
    try:
        f=(Path('/proc')/str(r['pid'])/'stat').read_text().rsplit(')',1)[1].split()
        return f[19]==str(r['start_ticks'])
    except (OSError,IndexError):return False
def lastrow(p):
    with p.open('rb') as f:f.seek(max(0,p.stat().st_size-16384));lines=f.read().splitlines()
    for raw in reversed(lines):
        try:return json.loads(raw)
        except ValueError:continue
    return {}
def lastline(p):
    if not p.is_file():return None
    with p.open('rb') as f:f.seek(max(0,p.stat().st_size-4096));lines=f.read().splitlines()
    return lines[-1].decode('utf-8','replace')[:300] if lines else ''
out={'observed_utc':datetime.now(timezone.utc).isoformat(),'attempt':attempt,'work':str(work),'seed':seed}
serial=read(work/'serial_launch.json');child=read(work/('s%d/launch.json'%seed))
out['serial_launch_present']=serial is not None;out['child_launch_present']=child is not None
out['serial_exit']=read(work/'serial_exit.json');out['child_exit']=read(work/('s%d/exit.json'%seed))
out['driver_alive']=alive(serial);out['child_alive']=alive(child)
out['prev_seed_exit']=read(work/('s%d/exit.json'%prev));out['prev_seed_complete']=(work/('s%d/seed_complete.json'%prev)).is_file()
out['next_seed_launched']=(work/('s%d/launch.json'%nxt)).is_file()
out['driver_last_line']=lastline(control/'serial_stdout.txt')
if isinstance(child,dict) and child.get('observed_utc'):
    out['child_launch_age_s']=int(time.time()-datetime.fromisoformat(child['observed_utc']).timestamp())
runs=list((root/'runs'/attempt/'runs').glob('*/step_log_rank0.jsonl'))
out['step_logs']=len(runs)
if len(runs)==1:
    last=lastrow(runs[0])
    out['last_step']={k:last.get(k) for k in ('epoch','batch_idx','global_step')};out['step_age_s']=int(time.time()-runs[0].stat().st_mtime)
lin=root/'runs'/attempt/'RUN_LINEAGE.jsonl'
if lin.is_file():
    last=lastrow(lin);out['lineage_last']={k:last.get(k) for k in ('kind','epoch','global_step')}
print('CL829_POLL',json.dumps(out,sort_keys=True,default=str),flush=True)
CL829_POLL
echo CL829_POLL_END

S07_STATUS

set -eu
R=/home/thsxw/mtr_formal_241/throughput06_20261206
cd "$R"
P="$R/production_s06_gpu0_20261209"
I="$R/inputs_full_s06_20261209"
B="$R/code/derived/womd_production_s06.py"
PY=/home/thsxw/cl870_mtr_5090_short/venv/bin/python
GPU=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
df -B1 --output=avail "$R"
tail -5 logs/build_full_s06_20261209.log
grep -qx 'FULL_INPUT_EXIT=0' logs/build_full_s06_20261209.log
test -s "$I/BUILD_RECEIPT.json"
CUDA_VISIBLE_DEVICES= "$PY" -B -c 'import json, pathlib, sys; r=pathlib.Path(sys.argv[1]); f=json.loads((r/"BUILD_RECEIPT.json").read_text()); assert tuple(f[k] for k in ("windows_matched","windows_failed","prefix_windows","prefix_actions","mtr_actions_formula_all_windows"))==(5858,0,5858,3150786,3150786); print("FULL_INPUT_BOUND",f["input_manifest_sha256"],f["selection_sha256"]);' "$I"
if nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader | grep -Fxq "$GPU"; then echo 'STOP: GPU0 occupied'; exit 2; fi
test "$(df -B1 --output=avail "$R" | tail -1 | tr -d ' ')" -ge 150323855360
test ! -e "$P"
test ! -e "$B"
printf '%s\n' 'f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2  code/derived/womd_throughput_gpu0.py' | sha256sum -c -
base64 -d > "$B" <<'FULL_LEDGER_SOURCE'
IiIiQ0w4Mjkgc2VlZCAwNiBXT01EIGZvcm1hbCBhbmQgc2luZ2xlLWFjdGlvbiBjZXJ0aWZpY2F0ZTsgbm8gbGFiZWxzIG9yIHNjb3JpbmcuIiIiCmltcG9ydCBhcmdwYXJzZQppbXBvcnQgaW8KaW1wb3J0IGpzb24KaW1wb3J0IG9zCmZyb20gcGF0aGxpYiBpbXBvcnQgUGF0aAoKaW1wb3J0IHdvbWRfdGhyb3VnaHB1dF9ncHUwIGFzIGIKCldJTkRPV1MgPSA1ODU4CkFDVElPTlMgPSAzMTUwNzg2CkdQVSA9ICJHUFUtMGIyYzcwOWEtNWQ3OS01NmI0LWI2NDQtMTRmMDJhM2NjMThmIgpSVU5fU0hBID0gImVmZGQ5OGY4M2FmODdlNzI1M2I2OWExMzYzMGVmMzlmZTk4ZDMwYWZjOTlmNTEzN2JiNmI0YjEzZDZmYjk1NDgiCkNLUFRfU0hBID0gIjM3ZDlhMDVlZDhmNTQwNWJlOTUxY2QwYWZkM2M0ZmRkM2IwYWVlOWViN2Y3YjQxMmMzZDg2ZDk1NjJiNDg3YjkiClJVTlRJTUUgPSBQYXRoKCIvaG9tZS90aHN4dy9tdHJfZm9ybWFsXzI0MS9ldm9fbmFzX2N1ZGFfcmVjb3ZlcnkxNiIpCgoKZGVmIGxvYWRfaW5wdXRzKHJvb3QpOgogICAgcmVjZWlwdCA9IGpzb24ubG9hZHMoKHJvb3QgLyAiQlVJTERfUkVDRUlQVC5qc29uIikucmVhZF90ZXh0KCkpCiAgICBpZiAocmVjZWlwdFsid2luZG93c19tYXRjaGVkIl0sIHJlY2VpcHRbIndpbmRvd3NfZmFpbGVkIl0sIHJlY2VpcHRbInByZWZpeF93aW5kb3dzIl0sCiAgICAgICAgcmVjZWlwdFsicHJlZml4X2FjdGlvbnMiXSwgcmVjZWlwdFsibXRyX2FjdGlvbnNfZm9ybXVsYV9hbGxfd2luZG93cyJdKSAhPSAoV0lORE9XUywgMCwgV0lORE9XUywgQUNUSU9OUywgQUNUSU9OUyk6CiAgICAgICAgcmFpc2UgYi5SZWZ1c2VkKCJmdWxsIGlucHV0IHBvcHVsYXRpb24gb3IgYWN0aW9uIHRvdGFsIGRvZXMgbm90IG1hdGNoIHJlZ2lzdHJhdGlvbiIpCiAgICBmaWxlcyA9IHJvb3QgLyAiSU5QVVQuanNvbiIsIHJvb3QgLyAiU0VMRUNUSU9OLmpzb24iCiAgICBkaWdlc3RzID0gW2Iuc2hhMjU2X2ZpbGUoc3RyKGYpKSBmb3IgZiBpbiBmaWxlc10KICAgIGlmIGRpZ2VzdHMgIT0gW3JlY2VpcHRbImlucHV0X21hbmlmZXN0X3NoYTI1NiJdLCByZWNlaXB0WyJzZWxlY3Rpb25fc2hhMjU2Il1dOgogICAgICAgIHJhaXNlIGIuUmVmdXNlZCgiaW5wdXQgZGlnZXN0IGRpZmZlcnMgZnJvbSBmdWxsIGJ1aWxkIHJlY2VpcHQiKQogICAgbWFuaWZlc3QsIHNlbGVjdGlvbiA9IFtqc29uLmxvYWRzKGYucmVhZF90ZXh0KCkpIGZvciBmIGluIGZpbGVzXQogICAgaXRlbXMgPSBtYW5pZmVzdFsid2luZG93cyJdCiAgICB3aW5kb3dzID0gc2VsZWN0aW9uWyJ3aW5kb3dzIl0KICAgIHBhaXJzID0gWyhpWyJtZXRhIl1bIndpbmRvd19pZCJdLCBpWyJzaGEyNTYiXSkgZm9yIGkgaW4gaXRlbXNdCiAgICBpZiBsZW4ocGFpcnMpICE9IFdJTkRPV1Mgb3IgbGVuKHt2WzBdIGZvciB2IGluIHBhaXJzfSkgIT0gV0lORE9XUyBvciBwYWlycyAhPSBbCiAgICAgICAgKHdbIndpbmRvd19pZCJdLCB3WyJucHpfc2hhMjU2Il0pIGZvciB3IGluIHdpbmRvd3NdOgogICAgICAgIHJhaXNlIGIuUmVmdXNlZCgib3JkZXJlZCB3aW5kb3dzIG9yIHNoYXJkIGRpZ2VzdHMgZGlmZmVyIikKICAgIHJldHVybiBtYW5pZmVzdCwgd2luZG93cywgZGlnZXN0cwoKCmRlZiBtYWluKCk6CiAgICBhcCA9IGFyZ3BhcnNlLkFyZ3VtZW50UGFyc2VyKCkKICAgIGFwLmFkZF9hcmd1bWVudCgic3RlcCIsIGNob2ljZXM9KCJmb3JtYWwiLCAiY2VydGlmaWNhdGUiLCAidmVyaWZ5X2Zvcm1hbCIsICJ2ZXJpZnlfY2VydGlmaWNhdGUiKSkKICAgIGFwLmFkZF9hcmd1bWVudCgiaW5wdXRzIiwgdHlwZT1QYXRoKQogICAgYXAuYWRkX2FyZ3VtZW50KCJyb290IiwgdHlwZT1QYXRoKQogICAgYXJncyA9IGFwLnBhcnNlX2FyZ3MoKQogICAgdmVyaWZpY2F0aW9uID0gYXJncy5zdGVwLnN0YXJ0c3dpdGgoInZlcmlmeV8iKQogICAgcGFja2luZyA9IGFyZ3Muc3RlcFs3Ol0gaWYgdmVyaWZpY2F0aW9uIGVsc2UgYXJncy5zdGVwCiAgICBzaXplID0gMTI4IGlmIHBhY2tpbmcgPT0gImZvcm1hbCIgZWxzZSAxCiAgICBmb2xkZXIgPSBhcmdzLnJvb3QgLyBwYWNraW5nCiAgICBtYW5pZmVzdCwgY2hvc2VuLCBkaWdlc3RzID0gbG9hZF9pbnB1dHMoYXJncy5pbnB1dHMpCiAgICBpZiB2ZXJpZmljYXRpb246CiAgICAgICAgcmVzdWx0ID0gYi5lbnRyeS5yZWFkYmFjayhmb2xkZXIpCiAgICAgICAgaWYgcmVzdWx0WyJsYWJlbHNfcmVhZCJdIG9yIGxlbihyZXN1bHRbIndpbmRvd3MiXSkgIT0gV0lORE9XUyBvciBzdW0od1siYWN0aW9ucyJdIGZvciB3IGluIHJlc3VsdFsid2luZG93cyJdKSAhPSBBQ1RJT05TOgogICAgICAgICAgICByYWlzZSBiLlJlZnVzZWQoImZ1bGwgbGVkZ2VyIHJlYWRiYWNrIGRlbm9taW5hdG9yIGRpZmZlcnMiKQogICAgICAgIGIuYXRvbWljX3dyaXRlX2pzb24oc3RyKGZvbGRlciAvICJSRUFEQkFDSy5qc29uIiksIHJlc3VsdCkKICAgICAgICBwcmludChmIlJFQURCQUNLX1BBU1Mge3BhY2tpbmd9IHtXSU5ET1dTfSB7QUNUSU9OU30iLCBmbHVzaD1UcnVlKQogICAgICAgIHJldHVybgogICAgaWYgcGFja2luZyA9PSAiY2VydGlmaWNhdGUiIGFuZCBub3QgKGFyZ3Mucm9vdCAvICJmb3JtYWwvUkVBREJBQ0suanNvbiIpLmlzX2ZpbGUoKToKICAgICAgICByYWlzZSBiLlJlZnVzZWQoImZvcm1hbCBtdXN0IHBhc3MgdGhlIGV4aXN0aW5nIHJlYWRiYWNrIGJlZm9yZSBjZXJ0aWZpY2F0ZSIpCiAgICBjZmcgPSBzdHIoUlVOVElNRSAvICJNVFJfV09NRF9TMjAyNjEwMDZfTkFTLmpzb24iKQogICAgZG9jdW1lbnQsIHZhbHVlcywgXyA9IGIubG9hZF9ydW5fY29uZmlnKGNmZywgUlVOX1NIQSkKICAgIGV4cGVjdGVkID0gZGljdCh2YWx1ZXNbInJlcXVpcmVkX3Byb2Nlc3NfZW52Il0sIENVREFfVklTSUJMRV9ERVZJQ0VTPUdQVSkKICAgIGlmIHtrOiBvcy5lbnZpcm9uLmdldChrKSBmb3IgayBpbiBleHBlY3RlZH0gIT0gZXhwZWN0ZWQ6CiAgICAgICAgcmFpc2UgYi5SZWZ1c2VkKCJwcm9kdWN0aW9uIGVudmlyb25tZW50IG9yIEdQVTAgVVVJRCBkaWZmZXJzIikKICAgIG1vZHMsIGVudHJ5X2NvZGUgPSBiLmltcG9ydF9lbnRyeV9wYWNrYWdlKHN0cihSVU5USU1FIC8gImVudHJ5X2V2byIpLCB2YWx1ZXMpCiAgICBja3B0LCByZWNlaXB0ID0gYi5yZXNvbHZlX2NoZWNrcG9pbnQobW9kcywgZG9jdW1lbnQsIHZhbHVlcywgNDAsIHJlcXVpcmVfdGVybWluYWw9VHJ1ZSkKICAgIGlmIGNrcHRbImNoZWNrcG9pbnRfc2hhMjU2Il0gIT0gQ0tQVF9TSEE6CiAgICAgICAgcmFpc2UgYi5SZWZ1c2VkKCJjaGVja3BvaW50IGRpZ2VzdCBkaWZmZXJzIikKICAgIHJ1bl9yZWNvcmQgPSBiLmNoZWNrX3J1bl9yZWNvcmQoY2twdFsicnVuX2RpciJdLCB2YWx1ZXMsIFJVTl9TSEEpCiAgICBtb2RlbCwgbm1zLCBpbmZvID0gYi5idWlsZF9yb3V0ZV9tb2RlbChtb2RzLCB2YWx1ZXMsIGNrcHRbImNoZWNrcG9pbnRfcGF0aCJdLCByZWNlaXB0KQogICAgYi50b3JjaC5jdWRhLnNldF9kZXZpY2UoImN1ZGE6MCIpCiAgICBpZGVudCA9IHsic2VlZCI6IGIuU0VFRCwgIm1vZGUiOiAicmVhbCIsICJkZXZpY2UiOiAiY3VkYTowIiwgInRvcmNoIjogYi50b3JjaC5fX3ZlcnNpb25fXywKICAgICAgICAgICAgICJtYXRtdWxfcHJlY2lzaW9uIjogYi50b3JjaC5nZXRfZmxvYXQzMl9tYXRtdWxfcHJlY2lzaW9uKCksICJwcmVkaWN0aW9uX2VudHJ5IjogInRyaWFsX2V2YWwubXRyX3ByZWRpY3Rpb25zIiwKICAgICAgICAgICAgICJlbnRyeV9zaGEyNTYiOiBiLnNoYTI1Nl9maWxlKHN0cihiLkNPREUgLyAiY2w3MjJfbXRyX3RyaWFsX2Rpc3BhdGNoL3RyaWFsX2V2YWwucHkiKSksCiAgICAgICAgICAgICAiY2hlY2twb2ludF9zaGEyNTYiOiBDS1BUX1NIQSwgImNoZWNrcG9pbnQiOiBja3B0WyJjaGVja3BvaW50X3BhdGgiXSwgImVwb2NoIjogNDAsCiAgICAgICAgICAgICAicnVuX2lkZW50aXR5IjogYi5SVU5fSURFTlRJVFksICJtdHJfc291cmNlX3NoYTI1NiI6IGluZm9bIm10cl9zb3VyY2Vfc2hhMjU2Il0sCiAgICAgICAgICAgICAibm1zX3NvdXJjZV9zaGEyNTYiOiBpbmZvWyJubXNfc291cmNlX3NoYTI1NiJdLCAiYW5jaG9yc19zaGEyNTYiOiB2YWx1ZXNbIm10ciJdWyJhbmNob3JzIl1bInNoYTI1NiJdLAogICAgICAgICAgICAgInJ1bl9jb25maWdfc2hhMjU2IjogUlVOX1NIQX0KICAgIGFkYXB0ZXIgPSBiLm10cl9hZGFwdGVyLkFkYXB0ZXIobW9kZWwsIG5tcywgYi5tdHJfcHJlZGljdGlvbnMsIGlkZW50LCAiY3VkYTowIikKICAgIG0sIGEsIF8sIF8gPSBiLmxvYWRfd2luZG93KGFyZ3MuaW5wdXRzLCBtYW5pZmVzdFsid2luZG93cyJdWzBdKQogICAgczRiID0gYi5zNGJfY2hlY2soYWRhcHRlciwgbSwgYSkKICAgIGlmIHM0YlsndmVyZGljdCddICE9ICdwYXNzJzoKICAgICAgICByYWlzZSBiLlJlZnVzZWQoJ2V4aXN0aW5nIFM0YiBlcXVpdmFsZW5jZSBjaGVjayBkaWQgbm90IHBhc3MnKQogICAgZm9sZGVyLm1rZGlyKCkKICAgIChmb2xkZXIgLyAidyIpLm1rZGlyKCkKICAgIGNvZGUgPSB7cC5uYW1lOiBiLnNoYTI1Nl9maWxlKHN0cihwKSkgZm9yIHAgaW4KICAgICAgICAgICAgKFBhdGgoX19maWxlX18pLCBQYXRoKGIuX19maWxlX18pLCBiLldPUksgLyAiZW50cnkucHkiLCBiLldPUksgLyAiZWRpdG9yLnB5IiwgYi5XT1JLIC8gIm10cl9hZGFwdGVyLnB5Iil9CiAgICBiLmF0b21pY193cml0ZV9qc29uKHN0cihmb2xkZXIgLyAiUlVOX0lERU5USVRZLmpzb24iKSwKICAgICAgICB7Im1vZGVsIjogaWRlbnQsICJsYXVuY2hfY29kZSI6IGNvZGUsICJpbnB1dF9zaGEyNTYiOiBkaWdlc3RzWzBdLCAic2VsZWN0aW9uX3NoYTI1NiI6IGRpZ2VzdHNbMV0sCiAgICAgICAgICJ0cmFpbmluZ19lbnRyeSI6IGVudHJ5X2NvZGUsICJ0cmFpbmluZ19yZWNvcmQiOiBydW5fcmVjb3JkLCAiczRiIjogczRiLCAic3RhcnRlZF91dGMiOiBiLnV0YygpfSkKICAgIGIuYXRvbWljX3dyaXRlX2pzb24oc3RyKGZvbGRlciAvICJIRUFERVIuanNvbiIpLAogICAgICAgIHsidmVyc2lvbiI6ICJtdHItcXVlcnktbGVkZ2VyLTEiLCAicGFja2luZyI6IHBhY2tpbmcsICJiYXRjaF9zaXplIjogc2l6ZSwgImNhY2hlX2hlYWRlcl9zaGEyNTYiOiBkaWdlc3RzWzBdLAogICAgICAgICAibW9kZWwiOiBpZGVudCwgImZyYW1lIjogYi5lbnRyeS5GUkFNRSwgIndpbmRvd19vcmRlciI6IFt3WyJ3aW5kb3dfaWQiXSBmb3IgdyBpbiBjaG9zZW5dLAogICAgICAgICAiY29kZSI6IGNvZGUsICJpbnB1dF9wcm9kdWNlciI6IG1hbmlmZXN0WyJwcm9kdWNlciJdLCAic2NpZW50aWZpY19sZWRnZXIiOiBGYWxzZX0pCiAgICByb3dzID0gW10KICAgIGZvciBpdGVtLCB3IGluIHppcChtYW5pZmVzdFsid2luZG93cyJdLCBjaG9zZW4pOgogICAgICAgIG1ldGEsIGFycmF5cywgZGlnZXN0LCBfID0gYi5sb2FkX3dpbmRvdyhhcmdzLmlucHV0cywgaXRlbSkKICAgICAgICBvdXQsIHNpZGUgPSBiLmVudHJ5LnJ1bl93aW5kb3coYWRhcHRlciwgbWV0YSwgYXJyYXlzLCBzaXplKQogICAgICAgIG4gPSBsZW4ob3V0WyJhX3R5cGUiXSkKICAgICAgICBpZiBuICE9IHdbIm5fYWN0aW9ucyJdIG9yIHNpZGVbImJhdGNoZXMiXSAhPSAod1siZm9ybWFsX2JhdGNoZXMiXSBpZiBzaXplID09IDEyOCBlbHNlIFsxXSAqIG4pOgogICAgICAgICAgICByYWlzZSBiLlJlZnVzZWQoInJlZ2lzdGVyZWQgd2luZG93IGNvdW50IG9yIGJhdGNoIG9yZGVyIGRpZmZlcnMiKQogICAgICAgIHNpZGUudXBkYXRlKGlucHV0X3NoYTI1Nj1kaWdlc3QsIHNlZWQ9Yi5TRUVELCBwYWNraW5nPXBhY2tpbmcsIGNoZWNrcG9pbnRfc2hhMjU2PUNLUFRfU0hBKQogICAgICAgIHBheWxvYWQgPSBpby5CeXRlc0lPKCkKICAgICAgICBiLm5wLnNhdmV6KHBheWxvYWQsIHNpZGVfanNvbj1iLm5wLmZyb21idWZmZXIoYi5jYW5vbmljYWxfanNvbihzaWRlKS5lbmNvZGUoKSwgZHR5cGU9Yi5ucC51aW50OCksICoqb3V0KQogICAgICAgIHJlbCA9ICJ3LyIgKyBiLnNoYXJkX2tleShtZXRhWyJ3aW5kb3dfaWQiXSkgKyAiLm5weiIKICAgICAgICBzaGEgPSBiLmF0b21pY193cml0ZV9ieXRlcyhzdHIoZm9sZGVyIC8gcmVsKSwgcGF5bG9hZC5nZXR2YWx1ZSgpKQogICAgICAgIHJvd3MuYXBwZW5kKHsid2luZG93X2lkIjogbWV0YVsid2luZG93X2lkIl0sICJmaWxlIjogcmVsLCAic2hhMjU2Ijogc2hhLCAibl9hY3Rpb25zIjogbn0pCiAgICAgICAgaWYgbGVuKHJvd3MpID09IDEgb3IgbGVuKHJvd3MpICUgMTAwID09IDA6CiAgICAgICAgICAgIHByaW50KGYiTEVER0VSX1BST0dSRVNTIHtwYWNraW5nfSB7bGVuKHJvd3MpfS97V0lORE9XU30iLCBmbHVzaD1UcnVlKQogICAgaWYgc3VtKHJbIm5fYWN0aW9ucyJdIGZvciByIGluIHJvd3MpICE9IEFDVElPTlM6CiAgICAgICAgcmFpc2UgYi5SZWZ1c2VkKCJmdWxsIGxlZGdlciBhY3Rpb24gdG90YWwgZGlmZmVycyIpCiAgICBiLmF0b21pY193cml0ZV9ieXRlcyhzdHIoZm9sZGVyIC8gIkxFREdFUi5qc29ubCIpLCAiIi5qb2luKGIuY2Fub25pY2FsX2pzb24ocikgKyAiXG4iIGZvciByIGluIHJvd3MpLmVuY29kZSgpKQogICAgcHJpbnQoZiJMRURHRVJfU0FWRUQge3BhY2tpbmd9IHtsZW4ocm93cyl9IHtBQ1RJT05TfSIsIGZsdXNoPVRydWUpCgoKaWYgX19uYW1lX18gPT0gIl9fbWFpbl9fIjoKICAgIG1haW4oKQo=
FULL_LEDGER_SOURCE
printf '%s\n' 'c982acf726d8bd61f37ea6aa67f76a863f8bfff925fc8fc8cd6f6d7f1afed692  code/derived/womd_production_s06.py' | sha256sum -c -
mkdir "$P"
cat > "$P/run.sh" <<'RUN_S06'
set -u
R=/home/thsxw/mtr_formal_241/throughput06_20261206
cd "$R" || exit 2
P="$R/production_s06_gpu0_20261209"
I="$R/inputs_full_s06_20261209"
B="$R/code/derived/womd_production_s06.py"
PY=/home/thsxw/cl870_mtr_5090_short/venv/bin/python
GPU=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
for step in formal certificate; do
  if nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader | grep -Fxq "$GPU"; then
    echo "LEDGER_PAUSED GPU0 occupied before $step $(date -Iseconds)"
    exit 2
  fi
  echo "LEDGER_STAGE_START $step $(date -Iseconds)"
  CUDA_VISIBLE_DEVICES="$GPU" "$PY" -B "$B" "$step" "$I" "$P"
  rc=$?
  echo "LEDGER_GPU_EXIT $step $rc $(date -Iseconds)"
  if [ "$rc" -ne 0 ]; then exit "$rc"; fi
  CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c 3 "$PY" -B "$B" "verify_$step" "$I" "$P"
  rc=$?
  echo "LEDGER_VERIFY_EXIT $step $rc $(date -Iseconds)"
  if [ "$rc" -ne 0 ]; then exit "$rc"; fi
done
echo "LEDGER_DONE $(date -Iseconds)"
RUN_S06
sha256sum "$P/run.sh"
nohup setsid bash "$P/run.sh" > "$P/production.log" 2>&1 < /dev/null &
echo "LEDGER_LAUNCH_PID=$!"
sleep 3
tail -10 "$P/production.log"
