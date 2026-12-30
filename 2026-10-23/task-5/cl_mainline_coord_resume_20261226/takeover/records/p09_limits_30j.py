from pathlib import Path
import hashlib,ast,json,zlib,base64
def sha(b):return hashlib.sha256(b).hexdigest()
pins={"cl30j2":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/h/limits/i/sw30i.sh","9714ae30459a008038faee57c3cdd1272a25afbe9683004b175153df2a851b02"],"cl30j0":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/h/limits/i/I30_r2.md","0d896578387a052e8c46a4a7674e1fca8cfbf45de8c426a1e6a7cfcd7f3794b9"],"cl30j1":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/h/limits/i/CLAIMS_I30_r2.txt","00ec7976109a66ef927c72ad37ab8948a22acd3ea2da60e7cc24ce62353a5f29"],"P09_LIMITS_30J":["cl_mainline_coord_resume_20261226/takeover/P09_LIMITS_30J.md","0a3e9bc0bdc220cc19a965b54c2efc5c4531c4f2bef20595e44930be27b1f48a"],"cP09_LIMITS_30J":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_LIMITS_30J.txt","eb816c24b841d886f1aaa978eedcd107111b731f4a7b4c99efc43a37d4fd527d"],"ol95":["cl131_post_seed2_tools/phase_b/ssh_log/12895_10.4.42.241/stdout.txt","63b86dad7f53469e8809493a1a415cf14f644b01af01a673cd2b29a57e313d3c"],"ml95":["cl131_post_seed2_tools/phase_b/ssh_log/12895_10.4.42.241/meta.json","8ad92c27745c14676f869cb87f0373e3cbeb9f53c15de3ecdf49283f2e26b293"],"rl95":["cl131_post_seed2_tools/phase_b/ssh_log/12895_10.4.42.241/request.txt","543733ce27c46cd715ecb33b34937b3c8f6c738d391515e0bbce780fb5ba7938"],"zl95":["cl131_post_seed2_tools/phase_b/ssh_log/12895_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"]}
b={k:Path(v[0]).read_bytes() for k,v in pins.items()}
assert all(sha(b[k])==v[1] for k,v in pins.items())
for k,c in [('cl30j0','cl30j1'),('P09_LIMITS_30J','cP09_LIMITS_30J')]:
 assert pins[k][1].encode() in b[c] and b[c].splitlines()[-1]==b'RESULT: PASS'
m=json.loads(b['ml95'])
assert m['n']==12895 and m['rc']==0 and m['host']=='10.4.42.241' and not b['zl95'] and m['end']>=m['start']
assert sha(b['ol95'])==m['stdout_sha256'] and sha(b['zl95'])==m['stderr_sha256']
assert b['cl30j2']==b['rl95'].replace(b'\r\n',b'\n') and sha(b['cl30j2'])==m['request_sha256']
fields={k:ast.literal_eval(v) for k,v in [line.split('=',1) for line in b['cl30j2'].decode().splitlines()[4:10]]}
decode=lambda x:zlib.decompress(base64.b64decode(x,validate=True))
a=json.loads(b['ol95'])
assert json.dumps(a,sort_keys=True,separators=(',',':')).encode()+b'\n'==b['ol95']
assert set(a)==set('code files identity kind loader oversight path pins root uid'.split())
assert a['kind']=='CL812_LIMITS_ONLY' and a['uid']==1000090 and a['root']==[2065,36447877] and a['code']==[2065,36447878] and a['oversight']==[2065,36447904]
assert a['path']=='/home/thsxw/wf_cg_dev_29o_a01/limits06_30i' and a['loader']==sha(decode(fields['HOST']))
assert sorted(a['pins'])==sorted(a['files'])==sorted(fields['BLOBS'])==sorted(fields['PINS'])==['cl812_limits30h.py','host30h_l.py','parent30h_l.py']
assert len({tuple(q) for q in (a['root'],a['code'],a['oversight'],a['identity'],*a['files'].values()) if q[0]==2065 and q[1]>0})==7
for k in a['files']:
 data=decode(fields['BLOBS'][k])
 assert list(fields['PINS'][k])==[len(data),sha(data)]==a['pins'][k] and sha(data).encode() in b['P09_LIMITS_30J']
 assert data==(Path(pins['cl30j2'][0]).parents[1]/k).read_bytes()
print(m['n'],m['start'],m['end'],a['kind'],'3 files',sum(x[0] for x in a['pins'].values()),'bytes; package and completion matched')
