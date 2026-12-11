"""Read back the recorded CL722 Phase B receipts and verify their result digests."""

import argparse
import hashlib
import json
import re
from pathlib import Path


T5 = Path(__file__).resolve().parent.parent
LOG = T5 / 'cl447_wayformer_train_h5_build/remote/ssh142_log'
WATCHED = re.compile(r'train_entry\.py|formal_daemon.*\.py|repack_daemon\.sh')
ADMIN = re.compile(r'\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|docker|podman|rm|rmdir|mv)\b')
EXPECTED_WAYFORMER = {'run_identity': 'formal-s20261008-v1', 'pid': 1040823,
                      'state': 'running', 'card': 'gpu1', 'same_account_live': True}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def nested(text, key):
    return json.loads(re.search(r'^' + key + r' (\{[^\n]+\})', text, re.M)[1])


def process_readback(text):
    wayformer = nested(text, 'WAYFORMER')
    gpu = nested(text, 'GPU0')
    assert wayformer == EXPECTED_WAYFORMER
    assert gpu['occupied'] is False
    assert gpu['nvidia_smi_mig_total_mib'] == 40443
    assert 'TASK_WORKLOAD_PROCESSES [] expected=[]' in text
    return {'wayformer': wayformer, 'gpu0': gpu, 'task_processes': []}


def artifact_readback(text, segment):
    paths = {}
    for path, raw_size, digest in re.findall(r'^ARTIFACT (\S+) (\d+) (\w+)$', text, re.M):
        paths[path] = {'size_bytes': int(raw_size), 'sha256': digest}
    payloads = {}
    for path, content in re.findall(r'^CONTENT (\S+\.json) (\{.*?^\})$', text, re.M | re.S):
        raw = (content + '\n').encode('utf-8')
        assert {'sha256': sha(raw), 'size_bytes': len(raw)} == paths[path], path
        payloads[Path(path).name] = json.loads(raw)
    terminal_path = f'trial_{segment}_terminal.txt'
    terminal = re.search(r'^CONTENT ' + re.escape(terminal_path) + r' (.+)$', text, re.M)[1]
    raw = (terminal + '\n').encode('utf-8')
    assert {'sha256': sha(raw), 'size_bytes': len(raw)} == paths[terminal_path]
    return {'terminal': terminal, 'artifacts': paths, 'jsons': payloads,
            'missing': re.findall(r'^MISSING (.+)$', text, re.M)}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--last-receipt', type=int, required=True)
    p.add_argument('--output', type=Path, required=True)
    a = p.parse_args()
    attempts = {}
    calls = []
    for number in range(68, a.last_receipt + 1):
        directory = LOG / f'{number:04d}_10.2.15.142'
        meta = json.loads((directory / 'meta.json').read_bytes())
        request = (directory / 'request.txt').read_bytes()
        assert sha(request.replace(b'\r\n', b'\n')) == meta['request_sha256'], number
        stdout = (directory / 'stdout.txt').read_bytes()
        stderr = (directory / 'stderr.txt').read_bytes()
        assert sha(stdout) == meta['stdout_sha256'], number
        assert sha(stderr) == meta['stderr_sha256'], number
        matches = [index for index, line in enumerate(request.decode('utf-8').splitlines(), 1)
                   if ADMIN.search(line) or WATCHED.search(line)]
        calls.append({'receipt': number, 'start': meta['start'], 'end': meta['end'], 'rc': meta['rc'],
                      'request_lines_matching_admin_or_watched_patterns': matches})
        text = stdout.decode('utf-8')
        marker = re.search(r'^CL722_PHASE_B_READBACK_PASS (\w+) (\w+)$', text, re.M)
        if marker is None:
            continue
        segment, phase = marker.groups()
        observed = {'receipt': number, 'timestamp': meta['end'], **process_readback(text)}
        if phase == 'post':
            observed.update(artifact_readback(text, segment))
        elif 'PAGE_CACHE {' in text:
            observed['page_cache'] = nested(text, 'PAGE_CACHE')
            observed['memory'] = nested(text, 'MEMORY_ENVELOPE')
        attempts.setdefault(segment, {})[phase] = observed
    result = {'receipt_scan': calls, 'attempts': attempts}
    with a.output.open('x', encoding='utf-8', newline='\n') as out:
        json.dump(result, out, indent=2, sort_keys=True)
        out.write('\n')
    for segment, attempt in attempts.items():
        if 'post' not in attempt:
            continue
        readback = attempt['post']
        result = readback['jsons'].get('trial_result.json', {})
        status = result.get('status', 'eval' if 'throughput' in result else 'missing')
        print(segment, readback['terminal'], status, 'post_receipt=', readback['receipt'])
    print('CL722_PHASE_B_RECEIPTS_VERIFIED', len(calls), 'scope=numbered CL722 wrapper receipts')


if __name__ == '__main__':
    main()
