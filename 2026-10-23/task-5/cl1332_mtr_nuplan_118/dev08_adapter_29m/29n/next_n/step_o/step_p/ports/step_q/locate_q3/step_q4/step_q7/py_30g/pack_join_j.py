"""Pure PC builder. Authentication and timing stay with the coordinator. No CLI."""
import hashlib, json, posixpath, re, shlex
SOURCES = {
  "C6730": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/probe_join_j.py",
    "76ed299b48052c1df1eae043b5252a1744215925fc900f8a4eea2e0cb8c870fb"
  ],
  "C8627": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_06G.in.json",
    "be31eb351f1a48572c12ee2a490562c18ce510ec1eb304d1ba8c7444f5aa9722"
  ],
  "C5010": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
    "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
  ],
  "C6113": [
    "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py",
    "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"
  ],
  "C5811": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RUNTIME_06H.json",
    "a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5"
  ],
  "C6126": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
    "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
  ],
  "C6117": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
    "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
  ],
  "C6315": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_06I2.json",
    "ac280e3f3b9cde2a53af9c9f12f552d374624203f3b4229d6bbdff2507265eef"
  ],
  "C6127": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
    "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
  ],
  "C6111": [
    "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
    "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
  ],
  "C5046": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
    "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
  ],
  "C6129": [
    "cl1332_mtr_nuplan_118/primary_29a/entry29.py",
    "f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8"
  ],
  "C3895": [
    "cl131_post_seed2_tools/phase_b/ssh_log.py",
    "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
  ],
  "C6717": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in",
    "2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6"
  ],
  "C5013": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
    "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
  ]
}
SCOPE = dict(step='01_s06_f3',seed=20261006,purpose='minimum_usability_gate')
DEST = 'cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/P06_JOIN_30J.sh'
COMMAND = 'python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script '+DEST+' --timeout 90'
MARK = b'@@CUSTODIAN_REAL@@'
def need(b,why):
    if not b:
        raise ValueError(why)
def sha(b):
    return hashlib.sha256(b).hexdigest()
def fixed(parts,k):
    b=parts[k]
    need(type(b) is bytes and sha(b)==SOURCES[k][1], 'source.'+k)
    return b
def config(parts):
    get=lambda k:json.loads(fixed(parts,k))
    w=get('C8627')
    s=get('C6126')['spec_template']
    route=get('C6127')['sequence'][0]
    r=get('C5811')
    pre=get('C6117')['scope_only']
    need(get('C6315')['runtime']==r and w['base_sha256']==SOURCES['C6126'][1], 'independent')
    need(all(route[k]==v for k,v in SCOPE.items()) and w['step']==s['step']==SCOPE['step']
         and s['seed']==SCOPE['seed'] and s['mode']=='f3', 'scope')
    lines=w['worker_template'].splitlines()
    export,=[v for v in lines if v.startswith('export ')]
    env=dict(v.split('=',1) for v in export.split()[1:])
    python=pre['interpreter']
    command,=[v.split(' ./start_probe.py ')[0] for v in lines if v.startswith('ionice ') and ' ./start_probe.py ' in v]
    need(command=='ionice -c 2 -n 7 taskset -c 0-7 nice -n 19 '+python+' -B'
         and python==r['python']['path'] and env['PYTHONPATH'].split(':')[0]==s['bundle']
         and env['CUDA_VISIBLE_DEVICES']=='' and env['PYTHONDONTWRITEBYTECODE']=='1', 'environment')
    measure=b''.join(fixed(parts,'C5010').splitlines(keepends=True)[:39])
    cfg=dict(scope=SCOPE, runtime=r, env=env, bundle=s['bundle'],control=s['control'],
             parents=pre['parents'],python=python,disk_pin=SOURCES['C6113'][1],measure_pin=sha(measure))
    return cfg,export,command,measure
def template(parts):
    cfg,export,command,measure=config(parts)
    # The temporary path slot is not a real filename and is refused if unfilled.
    code="import sys\nsys.path[0]="+repr(cfg['bundle'])+"\n"
    code+=fixed(parts,'C6730').decode('utf-8')+'\n'
    code+='main('+repr(cfg)+',"'+MARK.decode()+'",'+repr(fixed(parts,'C6113'))+','+repr(measure)+')\n'
    body=['nvidia-smi --help >/dev/null 2>&1 || exit $?','set -eu','ulimit -c 0','cd /',export,
          'exec '+command+' -c '+shlex.quote(code)]
    b=('\n'.join(body)+'\n').encode()
    need(b.count(MARK)==1 and b'\r' not in b,'format')
    return b
def bind(draft, draft_pin, real, real_pin):
    """Apply the authenticated realpath only. No open, no implicit fallback or second request."""
    need(sha(draft)==draft_pin and draft.count(MARK)==1,'draft')
    need(type(real) is str and real.startswith('/') and not real.startswith('//')
         and real!='/' and posixpath.normpath(real)==real and real.isprintable()
         and '@@CUSTODIAN_REAL@@' not in real, 'realpath')
    need(sha(real.encode('utf-8'))==real_pin,'custodian_path')
    # Inside a Python double-quoted literal enclosed by POSIX single quotes.
    literal=json.dumps(real,ensure_ascii=True)[1:-1].replace("'",r'\u0027').encode('ascii')
    return draft.replace(MARK,literal)
