"""Offline extraction, only recorded evidence listed below. Run from the T5 root."""
import csv, json, math, re, hashlib, datetime as dt
from pathlib import Path
out=Path(__file__).resolve().parent
evidence={
 "3": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\9416_10.4.42.241\\stdout.txt",
  "7e50556b196548509231d077732982633f3ccd9e0cacf311ac1e8ca17e2d9d8c"
 ],
 "4": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\9416_10.4.42.241\\meta.json",
  "1cb7598f29987305fe9733d9f132a029de6ae65c17b453f3b32f82932f17b1c0"
 ],
 "5": [
  "cl250_womd_eval_ledger_forward\\phase_b\\ssh_log\\0161_10.4.42.241\\stdout.txt",
  "580e4d087e6e3ae53ac4e1ee9ccba9a5db01324627d1b38b72d19025366b2026"
 ],
 "11": [
  "cl308_womd_noise_controls_presealing\\wave1\\fetched\\final\\gates\\GATE_R_20261006.json",
  "ef62b5069c2cea759eb5796aa505025d748a67bb627206bbf1a674742fd774e1"
 ],
 "12": [
  "cl308_womd_noise_controls_presealing\\wave1\\fetched\\final\\gates\\GATE_R_20261007.json",
  "9128af7907a66a906b1242f37a5c7d9308d2047cfd9b44043ecdbe090d0fb8be"
 ],
 "13": [
  "cl308_womd_noise_controls_presealing\\wave2\\records\\review_r_20261008\\GATE_R_20261008.json",
  "cef43b2885fafcfc15f5f7a28316934663c1617a6b8cbc16d25cd0fd073a85dc"
 ],
 "14": [
  "cl308_womd_noise_controls_presealing\\wave1\\fetched\\final\\gates\\GATE_V_20261006.json",
  "e7e710f0d9b55e9ae8e29eb0fc34165cf599f92c61d5874296ca06d478fe3b11"
 ],
 "15": [
  "cl308_womd_noise_controls_presealing\\wave1\\fetched\\final\\gates\\GATE_V_20261007.json",
  "118c61a3bf8a47e0acc25062c6a435e376a95fb15807885ac5ae506975b0f537"
 ],
 "16": [
  "cl308_womd_noise_controls_presealing\\wave2\\records\\review_w2a_close\\GATE_V_20261008.json",
  "5a34bbfd52b3366824dfc6127d79e306dea1482dd139fa92ed88f688ea7321c7"
 ],
 "26": [
  "cl1005_multi_object_autobot_dev\\womd_port\\results\\v4\\free_v4\\FREE_20261006.json",
  "b15826f692cb6cb25676d5b52c590c8ef31915951dd2627c556622ceb55cd405"
 ],
 "27": [
  "cl1005_multi_object_autobot_dev\\womd_port\\results\\v4\\free_v4\\FREE_20261007.json",
  "8bb17b675bed97b474cfd59ca8e49d4e6539da2d93cc2bbb553aff08f34d1492"
 ],
 "28": [
  "cl1005_multi_object_autobot_dev\\womd_port\\results\\v4\\free_v4\\FREE_20261008.json",
  "be6c252bf95c173c64275d2113af8b826417dba6577177abb521b60646a05d18"
 ],
 "33": [
  "cl788_wayformer_ledger_stage_b\\records\\s20261006_formal_first_readback\\formal_header.json",
  "147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b"
 ],
 "34": [
  "cl788_wayformer_ledger_stage_b\\records\\S07_PACKING_INVESTIGATION_20261206_01_EXTRACT.json",
  "bfe2cbb07b8408f98aa153b1232a483d13dcfcc2b87192c01044b7b165b72489"
 ],
 "35": [
  "cl788_wayformer_ledger_stage_b\\records\\S08_PACKING_INVESTIGATION_20261206_01.json",
  "dfdcc55274978afede858b1a4bbf8d627c05246726ad825db6bf726f141d36cb"
 ],
 "61": [
  "cl999_heldout_protected_build_prep\\exec_build\\cl999d\\records\\w1_241_walk_console.txt",
  "30aa7d856995bb2028df2b12b5988790f3af149d673b7acb8ad6518ff083bc98"
 ],
 "67": [
  "cl250_womd_eval_ledger_forward\\phase_b\\ssh_log\\0119_10.4.42.241\\stdout.txt",
  "da739b58a3cea960f98b37024c39d2ce8bffd41fb6d4790087b8592adca9ce9e"
 ]
}
def read(i):
    p,h=evidence[str(i)]
    b=Path(p).read_bytes()
    if hashlib.sha256(b).hexdigest()!=h: raise ValueError(p)
    return b.decode("utf-8-sig")
def lines(i): return read(i).splitlines()
def obj(i): return json.loads(read(i))
def tsv(i): return list(csv.DictReader(lines(i),delimiter="\t"))
def export(name,columns,data):
    with (out/name).open("x", encoding="utf-8", newline="") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(columns.split())
        w.writerows(data)
assert obj(4)['rc']==0 and obj(4)['stdout_sha256']==evidence["3"][1]
gpu={}
for l in lines(5)[:2]:
    n,model,uuid=re.match(r"GPU (\d+): (.*?) \(UUID: (GPU-[^)]+)\)",l).groups()
    gpu[uuid]=(n,model)
def record(n):
    return json.loads(lines(3)[n-1].split(" ",1)[1])
rows=[]
audit=[]
for i in range(3):
    n=i*4+2
    a,c,r,f=[record(j) for j in range(n,n+4)]
    s=a["seed"]
    assert s==r["seed"]==f["seed"]==20261006+i
    F=a["values"]
    gi,gt=gpu[F["device"]]
    assert int(gi)==F["gpu"]
    assert not any(x in a['keys'] for x in ('torch','numpy','python'))
    rows.append(['AutoBot WOMD',s,'F',241,'GPU'+gi+' '+gt,'NA','NA',F['matmul_precision'],F['batch_size'],f"header; resumed={a['resumed']}; console_lines={c['lines']}",f"C03:{n}-{n+1} C05:1-2"])
    R,V=obj(11+i),obj(14+i)
    for role,d,src in [('R',R,11+i),('V',V,14+i)]:
        u=d['adapter_env']
        g,m=gpu[u['CUDA_VISIBLE_DEVICES']]
        assert u['device_uuid_formal']==F['device'] and u['gpu_name']==m
        z=u['identity']
        rows.append(['AutoBot WOMD',s,role,241,'GPU'+g+' '+m,z['torch'],f"CUDA {z['cuda']} cuDNN {z['cudnn']}",u['float32_matmul_precision'],d.get('batch_size','F replay'),'direct',f'C{src}:1-48,80-116'])
    inv=R['investigation']
    investigations=inv['windows']
    equal=sum(x['E1_formal_batch_rebuilt_bitwise_equal'] and x['E2_repeat_deterministic'] and x['E2_s0_repeat_formal_size_bitwise_equal'] for x in investigations)
    audit.append([s,gi,gpu[R['adapter_env']['CUDA_VISIBLE_DEVICES']][0],gt,1000*R['max_abs_traj_xy30_m'],R['top1_diff'],len(investigations),equal,V["counts"]["equal"],V['counts']['shards'],V['counts']['actions'],f'C{11+i}:12-37,235-295 C{14+i}:80-116'])
    y=obj(26+i)
    z=y['child']
    pid=next(j['pid'] for j in y['child_events'] if j['event']=='child_ready')
    rows.append(['AutoBot WOMD',s,'multi-object FREE',241,z['device'],z['torch'],'CUDA '+z['cuda'],z['matmul_precision'],'config','child PID '+str(pid)+'; replay only',f'C{26+i}:8-31 C31:97-110'])
    line=[56,148,229][i]
    d=json.loads(lines(67)[line-1]); z=d['model']
    assert str(s) in z['checkpoint_path']
    link=126+i*18
    assert z['checkpoint_sha256'] in lines(61)[link-2]
    rows.append(['AutoBot nuPlan',s,'development F',241,z['device'],z['torch'],'CUDA '+z['cuda'],z['matmul_precision'],d['batch_size'],'original header',f'C67:{line} C61:{link-1}-{link+10}'])
    ru,fu=r['values'],f['values']
    assert fu['reference_seal_sha256']==r['receipt_sha256'] and fu['model']==ru['model']
    for j,(z,phase) in enumerate([(ru,'reference'),(fu,'F')]):
        m=z['model']
        rows.append(['Wayformer WOMD',s,phase,241,z['device_name'],m['torch'],'Python '+z['python']+' NumPy '+z['numpy'] if 'python' in z else 'NA',m['precision'],z.get('batch','128 by code'),'header & reference link; stage only',f'C03:{n+2+j} C20:71-72 C21:1,89-92'])
    dd=[obj(33),obj(34)['headers_and_completes'][0]['headers']['formal'],obj(35)['scope_and_headers']['header_identity']][i]
    m=dd['model']
    rows.append(['Wayformer nuPlan',s,'development F',142,m['device'],m['torch'],'NA',m['precision'],dd['batch_size'] if i<2 else obj(35)['scope_and_headers']['batch_size']['formal'],'original header or preserved fields',['C33:1','C34:441-461','C35:418-435'][i]])
for row in audit:print(*row)
for row in rows[:8]:print(*row)
export('R_V_CL1280.tsv','seed F_GPU R_GPU model R_peak_mm R_top_changes investigated E1_and_E2 V_identical_windows V_windows V_actions source',audit)
export('PROCESS_CL1280.tsv','model seed role host device Torch other precision batch evidence source',rows)
