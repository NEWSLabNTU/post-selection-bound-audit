"""Administrative reference only. No package import, execution or path discovery."""
import sys, ast, hashlib, json
from pathlib import Path
base=Path(__file__).resolve().parent
files=[
 [
  8901,
  "cl1332_mtr_nuplan_118/exec/EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
  "10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2"
 ],
 [
  8902,
  "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 [
  8903,
  "wayformer_posttraining_ports/policy31/cl1206_7b/fit241/sign.json",
  "9b8ff88de7a6e3137958acd912ef82b2022faa927069c7cff06a9001d43cb5a9"
 ],
 [
  8904,
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/env01/HANDOFF_CGDEV29O_ENV01_r2.md",
  "e87efb74438dcb091cf7fcbf2bc87dd2138750ce578f730b610c08dccf30896f"
 ],
 [
  8905,
  "cl131_post_seed2_tools/phase_b/ssh_log/12849_10.4.42.241/meta.json",
  "08d68d4687a7712ff5f71562597bb9dcc247a746e7eeca7e424b16b61858936c"
 ],
 [
  8906,
  "cl131_post_seed2_tools/phase_b/ssh_log/12849_10.4.42.241/stdout.txt",
  "a1523650499afa083c6efbe1e6f1d5690e45a09edcd65d3929441d3a468c8d47"
 ],
 [
  8907,
  "cl_mainline_coord_resume_20261226/takeover/records/check_env_12849.txt",
  "7b0bee5861fe50e06c6e1daa572f68e4fbe9b03863c803cce2281b4585fd7461"
 ],
 [
  8908,
  "cl1331_wf_nuplan_142/primary_29a/HANDOFF_P09_29A.md",
  "9d28590e250b80f4eec0f9692a05fa2979a29b4aa8c1b6af6a9334655cf1839d"
 ],
 [
  8909,
  "cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md",
  "11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35"
 ],
 [
  8910,
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_P06_APPOINTMENTS_29H.txt",
  "73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57"
 ],
 [
  8911,
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/records/basis_pc.txt",
  "ca52671d661d64cfecc0105b9b0e45f69ac53a024eae8e880ce06fc1b0f1ef21"
 ],
 [
  7015,
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 [
  7949,
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/program/host_q2.py",
  "490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7"
 ]
]
def sha(raw):
    return hashlib.sha256(raw).hexdigest()
def check(label,x,y):
    print(label,'observed',x,'expected',y)
    if x!=y:raise ValueError(label)
def main():
    def pins(stage):
        for f,pre in zip([Path(__file__),base/'env6.tsv'],sys.argv[1:]):
            check(stage+' '+f.name,sha(f.read_bytes()),pre)
    check('arguments',len(sys.argv),3)
    pins('before')
    docs={}
    for i,name,pin in files:
        raw=(Path.cwd()/name).read_bytes()
        check('C'+str(i),sha(raw),pin)
        docs[i]=raw.decode('utf-8-sig')
    def row(i,n):return docs[i].splitlines()[n-1]
    check('authority','P09 的 241 写端与主机' in docs[7015],True)
    check('assignment','241 评分主机与写端' in row(8909,7),True)
    check('appointed',('draft sha256 after fill: '+dict((i,h) for i,p,h in files)[8909] in docs[8910],
          docs[8910].splitlines()[-1]),(True,'RESULT: PASS'))
    check('request','与 Wayformer 评分那台比' in row(8901,28),True)
    check('basis','本次独立核准版本' in row(8902,5),True)
    sig=json.loads(docs[8903])
    env=json.loads(row(8906,2))
    meta=json.loads(docs[8905])
    host={x.targets[0].id:x.value.value for x in ast.parse(docs[7949]).body if isinstance(x,ast.Assign)
          and isinstance(x.targets[0],ast.Name) and isinstance(x.value,ast.Constant)}
    check('SSH identity',(meta['n'],meta['host'],env['host'],env['status']),
          (12849,'10.4.42.241',host['SITE'],'OBSERVE_ONLY'))
    print('time',meta['start'],meta['end'])
    _,v,exe=sig['python']
    table=sig['packages']
    names=[q[0].lower() for q in table]
    for lib in ['numpy','h5py']:
        check(lib+' instances',names.count(lib),1)
    versions=[v.split()[0]]+[table[names.index(k)][1] for k in ('numpy','h5py')]
    check('registered versions',versions,['3.10.22','2.2.6','3.16.0'])
    catalog=sha((json.dumps(table,sort_keys=True,separators=(',',':'))+'\n').encode('ascii'))
    expected=[host['SITE'],exe,sha(v.encode()),len(table),catalog]
    check('software pins',[host[k] for k in ('PYTHON','VERSION','TABLE')],expected[1:3]+expected[4:])
    def projection(o):
        return [o[k] for k in ('host','python_sha256','version_sha256','packages','catalog_sha256')]
    check('reference',projection(env),expected)
    for key in ('host','python_sha256','version_sha256','packages','catalog_sha256'):
        case=dict(env)
        case[key]=case[key]+1 if type(case[key]) is int else case[key]+'!'
        check('one mismatch '+key,projection(case)==expected,False)
    pins('after')
    print('PASS administrative host and versions only. No score process assertion.')
if __name__=='__main__':main()
