"""Run the complete F4a generation-one checker against the original saved evidence."""
import ast
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re
import runpy
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
S8 = BASE / 'c849' / 's8_f4_01'
CASE = BASE / 'c849F4aS8'
CAND = BASE / 'amendment04_revision12_candidate' / 'amendment04'
FILES = {
    'witness': (CASE/'records/witness_g1.stdout.txt', '4f39a1853de814f694cdf84d75f36aa84129ea565b8cc60cb8ba12d1114a9a8d'),
    'log': (CASE/'records/synthetic_log_g1.md', '20b64a03ab388cb54d3185de7b6141aa3638cb84ad31fc5c673e8481500b294e'),
    'initial': (CASE/'records/initial_copy.json', '8aa3e062736be54e7ec0b2327f9acca2ceafa0514bad7b1549fee7787eb26c1a'),
    'baseline': (S8/'SYNTHETIC_BASELINE.md', 'b44ad76d5248a1af9dbd6519b2305ce5072465a4060defeef58c032a8d334024'),
    'prepared': (CASE/'PREPARED.json', 'e18b8ab6425f2d3038b499e7a83773dbe8bf7d453466c5ada661bdd31a6aa2e4'),
    'controller': (CAND/'cl286_controller.py', 'c8317837ad017df42ad2447b65a0910e89626ea6540982311881202cec0734af'),
    'truth': (CAND/'cl286_truth.py', 'b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611'),
    'old_checker': (S8/'f4_predicates.py', '2ffc3d9fd565eabc9b24b9030c8d7556c80c0f57e94c6d853caa7a4100ac819f'),
    'exercise': (S8/'f4_check.py', '8a0e7c09c78305e4cf5a0fed7a18ad34967da06ddcd543730bccd77fb6cca51e'),
}
BAD = '0'*64
# Each path is below A2 evidence. A change is applied to one deep copy only.
CASES = [
    ('acknowledged_record.freeze_sha256', BAD, 'durable freeze identity'),
    ('acknowledged_record.bindings_sha256', BAD, 'durable bindings identity'),
    ('acknowledged_record.role', 'A1', 'durable role identity'),
    ('acknowledged_record.acknowledgement.after_sha256', BAD, 'durable acknowledgement'),
    ('envelope_record.run_id', 'other', 'envelope identity'),
    ('envelope_record.mode', 'preflight', 'envelope identity'),
    ('ack_record.run_id', 'other', 'response binding'),
    ('ack_record.mode', 'preflight', 'response binding'),
    ('ack_record.payload_sha256', BAD, 'response binding'),
    ('envelope_record.payload_sha256', BAD, 'original payload binding'),
    ('actual', BAD, 'original payload binding'),
    ('envelope', BAD, 'data hashes'), ('ack', BAD, 'data hashes'),
    ('acknowledged', BAD, 'data hashes'),
]

def extracted(raw, names, environment, filename):
    tree = ast.parse(raw, filename=filename)
    nodes = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name in names]
    if sorted(node.name for node in nodes) != sorted(names):
        raise ValueError('exact native helper definitions missing')
    exec(compile(ast.Module(body=nodes,type_ignores=[]),filename,'exec'),environment)
    return SimpleNamespace(**{name: environment[name] for name in names})

def main():
    results = []
    raw = {}
    def record(name, expected, observed):
        row = dict(property=name, expected=expected, observed=observed)
        print(json.dumps(row, ensure_ascii=True), flush=True)
        results.append(row)
        if expected != observed:
            raise AssertionError(row)
    for name,(path,pin) in FILES.items():
        raw[name] = path.read_bytes()
        record('SHA-256 '+name, pin, hashlib.sha256(raw[name]).hexdigest())
    checker = runpy.run_path(str(HERE/'f4_predicates.py'))
    ct = extracted(raw['controller'], ('last_number','receipt_entry','receipt_text','existing_receipt'),
                   dict(re=re, json=json, hashlib=hashlib), str(FILES['controller'][0]))
    validate = extracted(raw['exercise'], ('validate',), {'ORDER':checker['ORDER']}, str(FILES['exercise'][0])).validate
    marker = 'F4_WITNESS '
    lines = [line for line in raw['witness'].decode().splitlines() if line.startswith(marker)]
    record('witness marker count', 1, len(lines))
    row = json.loads(lines[0][len(marker):])
    initial_record = json.loads(raw['initial'])
    initial = initial_record['number']
    log = raw['log']
    prepared = json.loads(raw['prepared'])
    record('baseline SHA in original copy', FILES['baseline'][1], initial_record['sha256'])
    record('baseline number in original copy', ct.last_number(raw['baseline']), initial)
    record('retained baseline prefix', True, log.startswith(raw['baseline']))
    record('original launch nonce', '71766aa3a1a64ea7a61a38621e1961f3', row['launch']['request'])
    validate(ct, row, 'capacity_refused', 2, 1, FILES['log'][0], initial, 'F4a')
    record('original generation-one validation', 'accepted', 'accepted')
    def args(sample,logbytes):
        return ct, 'F4a', sample, None, 'capacity_refused', 2, 1, logbytes, initial, prepared
    checker['check'](*args(row,log))
    record('complete repaired generation-one predicate','accepted','accepted')
    inherited = checker['controls'](*args(row,log))
    record('applicable inherited controls', ['bound revision','completed receipt','unused evidence'],
           [item['control'] for item in inherited])
    for item in inherited:
        record('inherited '+item['control'],item['expected'],item['observed'])
    def reject(label, expected, sample, logbytes):
        try:
            checker['check'](*args(sample,logbytes))
        except ValueError as exc:
            record(label, 'ValueError: '+expected, 'ValueError: '+str(exc))
        else:
            record(label, 'ValueError: '+expected, 'accepted')
    for field, replacement, expected in CASES:
        sample = deepcopy(row)
        target = sample['roles']['A2']
        parts = field.split('.')
        for key in parts[:-1]:
            target = target[key]
        if target[parts[-1]] == replacement:
            raise ValueError('ineffective mutation: '+field)
        target[parts[-1]] = replacement
        reject('A2.'+field, expected, sample, log)
    # Change just the authoritative local timestamp field of the final section.
    # Its spelling remains valid and section reconstruction proceeds to hash/equality.
    stamp = row['roles']['A2']['ack_record']['acknowledgement']['local_time']
    key = ('控制端追加时间：'+stamp+'\n').encode()
    record('target timestamp occurrence',1,log.count(key))
    changed = log.replace(key,key.replace(b'23:32:37',b'23:32:38'),1)
    record('one changed log byte',1,sum(x!=y for x,y in zip(log,changed)))
    reject('A2 synthetic log timestamp','desktop log linkage',row,changed)
    output = dict(passed=True, witness_sha256=FILES['witness'][1],
                  inputs={k:v[1] for k,v in FILES.items()},results=results)
    with (HERE/'records/ACK_CONTRACT_RESULT.json').open('x',encoding='utf-8') as stream:
        json.dump(output,stream,indent=2,ensure_ascii=False)
        stream.write('\n')

if __name__=='__main__':
    main()
