from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parent;T=R.parents[1]
sources=['cl866_cl286_fable_process_consult/s10_dispatch/REPORT_CL849_S10_ATTENDED_F4_STOP.md','cl286_noise_controls_execution/c849/s7_f4_01/payload/f4_main_driver.py','cl286_noise_controls_execution/c849/s7_f4_01/payload/f4_main_auth.py','cl286_noise_controls_execution/c849/s7_f4_01/payload/check_main.py','cl286_noise_controls_execution/c849/s7_f4_01/payload/p14_common.py','cl286_noise_controls_execution/c849/s9_ack_contract_01/future_ssh_records/F4main.stderr.txt','cl286_noise_controls_execution/amendment04_revision12_candidate/amendment04/cl286_runtime.py','cl286_noise_controls_execution/amendment04_revision12_candidate/amendment04/cl286_truth.py']
sources += ['cl862_cl286_s5_gate/SUPPLEMENT_CL849_S6_SYNTHETIC_F4_r3.md','cl286_noise_controls_execution/c849/s7_f4_01/payload/cl822_scope.py','cl286_noise_controls_execution/c849/s9_ack_contract_01/future_ssh_records/F4main.before.json','cl286_noise_controls_execution/c849/s9_ack_contract_01/future_ssh_records/F4main.stdout.txt']
manifest=[];parts=[]
for name in sources:
 b=(T/name).read_bytes();h=hashlib.sha256(b).hexdigest();manifest.append(dict(path=name,sha256=h));parts.append('\n## '+name+'\nSHA256 '+h+'\n'+''.join(f'{i}: {line}\n' for i,line in enumerate(b.decode('utf8').splitlines(),1)))
(R/'APPENDIX_r2.md').write_text(''.join(parts),encoding='utf8')
(R/'SOURCE_MANIFEST_r2.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
print(json.dumps(manifest));print('appendix',hashlib.sha256((R/'APPENDIX_r2.md').read_bytes()).hexdigest())
