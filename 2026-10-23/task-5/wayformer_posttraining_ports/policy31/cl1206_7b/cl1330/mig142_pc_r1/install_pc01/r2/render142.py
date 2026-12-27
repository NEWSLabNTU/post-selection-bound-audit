"""PC library only. No CLI, credentials, approval, ticket issuance or SSH.
Original desk must first verify both code digests and the grant, issue, time and slot.
Return a single ASCII script for the approved 142 wrapper. No argv payload or stage.
"""
import hashlib,json,re

NAME='WF142_SOFTWARE_ONLY'
PROGRAM='9959461f5185acfe02c528d3892adf00f41b50bbaab6299d7983f9a9977f6744'
ARCHIVE='e648a7b79d0c2b09f11f9c52e7b47cd99c6d4bcb95c198117c52e7177ce3cde9'
MANIFEST='3d39728eb41c36303f3964e6fd73fc0d33d08cb1d12327733b9bb6f1840fbe7d'
PROPOSAL='7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502'
def pack(t):return json.dumps(t,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def H(b):return hashlib.sha256(b).hexdigest()
def render(ticket,program,archive,manifest):
    grant=ticket['grant']
    if not re.fullmatch('[0-9a-f]{64}',grant) or grant=='0'*64:raise ValueError('grant')
    expected=dict(number=NAME,scope=NAME,program=PROGRAM,archive=ARCHIVE,manifest=MANIFEST,
                  proposal=PROPOSAL,grant=grant)
    if pack(ticket)!=pack(expected) or (H(program),H(archive),H(manifest))!=(PROGRAM,ARCHIVE,MANIFEST):
        raise ValueError('software ticket')
    # Hex payloads travel only as stdin source for a fresh isolated interpreter.
    head='nvidia-smi --help >/dev/null || exit $?\nset -euo pipefail\numask 077\nulimit -c 0\nexport CUDA_VISIBLE_DEVICES=""\n'
    head+="/home/thsxw/cl464/venv310/bin/python -IBS - <<'WF142_SOFTWARE'\n"
    src='\n'.join([
        'import sys,json,hashlib',
        'try:',
        '    t=json.loads(bytes.fromhex('+repr(pack(ticket).hex())+'))',
        '    code=bytes.fromhex('+repr(program.hex())+')',
        '    if hashlib.sha256(code).hexdigest()!=t["program"]:raise ValueError()',
        '    ns={}',
        '    exec(compile(code,"put142.py","exec"),ns)',
        '    blob=bytes.fromhex('+repr(archive.hex())+')',
        '    manifest=bytes.fromhex('+repr(manifest.hex())+')',
        '    result=ns["run"](t,blob,manifest)',
        '    sys.stdout.buffer.write(ns["pack"](result)+b"\\n")',
        'except BaseException:',
        '    print("HOLD",flush=True)',
        '    sys.exit(1)',
        ''])
    compile(src,'<WF142_SOFTWARE_ONLY>','exec')
    return (head+src+'WF142_SOFTWARE\n').encode('ascii')
