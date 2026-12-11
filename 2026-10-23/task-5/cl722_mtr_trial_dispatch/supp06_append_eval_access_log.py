"""Append a single verified CL722 input-build entry to the published WOMD log."""

import argparse
import base64
import hashlib
import json
import os
from pathlib import Path


HERE = Path(__file__).resolve().parent
T5 = HERE.parent
OUT = HERE / 'records/supp06_20261129'
REMOTE = T5 / 'cl250_womd_eval_ledger_forward/phase_b/ssh_log'
PUBLISHED = T5 / 'cl250_womd_eval_ledger_forward/WOMD_EVAL_TRUTH_ACCESS_LOG.md'
PREFIX_SHA = '19825cd797b5974e4fe41da7cbc6632ef02a2002212d95fa3d1c1b781f71006b'
RELEASE_SHA = '77894ca9f0c4f4eb8e1d57deb7167a43ee7b8a7fe70b630e96fb3b1ae609839e'
EXEC_SHA = 'b55d0073b7e533866e384fe28ecf4d984a3c54fa6f81fcd06dad1dea1fabd47a'
POSTCHECK_SHA = '25a1bd2f901e7b422317a0151a138fae35e7b0a7c3e144bb200311c8afd24c89'
TITLE = '## 241 CL722 Supplement 06 WOMD MTR 評估輸入建置'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def audit(number):
    folder = REMOTE / f'{number:04d}_10.4.42.241'
    meta = json.loads((folder / 'meta.json').read_bytes())
    output = (folder / 'stdout.txt').read_bytes()
    error = (folder / 'stderr.txt').read_bytes()
    request = (folder / 'request.txt').read_bytes()
    assert (meta['host'], meta['n'], meta['rc'], meta['stdout_sha256'], meta['stderr_sha256']) == (
        '10.4.42.241', number, 0, sha(output), sha(error))
    assert meta['request_sha256'] in {sha(request), sha(request.replace(b'\r\n', b'\n'))}
    return meta, output.decode('utf-8')


def value(output, marker):
    values = [line.partition(' ')[2] for line in output.splitlines() if line.startswith(marker + ' ')]
    item, = values
    return item


def build_entry(number):
    launch, _ = audit(197)
    _, observed_live = audit(198)
    post, output = audit(number)
    assert launch['request_sha256'] == EXEC_SHA and post['request_sha256'] == POSTCHECK_SHA
    verified = json.loads(value(output, 'SUPP06_EVAL_POSTCHECK_RECEIPT'))
    raw = base64.b64decode(json.loads(value(output, 'SUPP06_EVAL_ACCESS_RAW_B64')), validate=True)
    start, end = (json.loads(line) for line in raw.splitlines())
    pid = int(value(observed_live, 'SUPP06_EVAL_CHILD_GPU_HIDDEN'))
    assert start['kind'] == 'start' and end['kind'] == 'end' and start['pid'] == end['pid'] == pid
    assert verified['receipt']['files']['INPUT_PROCESS_ACCESS.jsonl'] == {'bytes': len(raw), 'sha256': sha(raw)}
    assert verified['group_keys'] == verified['record_proofs'] == end['stored_scenarios'] == end['deserialized_scenarios'] == 5858
    assert start['output_future_field_count'] == end['output_future_field_count'] == verified['future_fields_stored'] == 0
    assert start['time'] < end['time']
    annotated = '\n'.join(json.dumps({**row, 'access_accounting': 'build, not a read'}, sort_keys=True, ensure_ascii=False)
                          for row in (start, end))
    result = (
        f'\n\n{TITLE}\n\n'
        '此次作業記為建置輸入（build, not a read）。場景反序列化後即清除未來幀。'
        '共反序列化 5,858 場景，儲存 5,858 筆，儲存未來欄位 0。\n\n'
        f'241 續接紀錄 `{verified["root"]}/INPUT_PROCESS_ACCESS.jsonl` SHA-256 `{sha(raw)}`。\n\n'
        f'```jsonl\n{annotated}\n```\n'
    ).encode('utf-8')
    return result, {'postcheck_receipt': number, 'postcheck_stdout_sha256': post['stdout_sha256'], 'released_script_sha256': EXEC_SHA,
                    'remote_continuation_sha256': sha(raw), 'access': [start, end], 'observed': verified}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('postcheck_receipt', type=int)
    args = parser.parse_args()
    assert sha((HERE / 'RELEASE_CL722_SUPP06_WOMD_EVAL_BUILD_r2.md').read_bytes()) == RELEASE_SHA
    addition, audit_record = build_entry(args.postcheck_receipt)
    entry_copy = OUT / 'womd_eval_published_access_append_20261130.md'
    receipt = OUT / 'womd_eval_published_access_append_receipt_20261130.json'
    assert not entry_copy.exists() and not receipt.exists()
    assert PUBLISHED.resolve(strict=True) == PUBLISHED
    import msvcrt
    with PUBLISHED.open('r+b') as target:
        msvcrt.locking(target.fileno(), msvcrt.LK_NBLCK, 1)
        before = target.read()
        if sha(before) != PREFIX_SHA or TITLE.encode() in before:
            raise ValueError('Published log changed or already includes this build')
        target.seek(0, 2)
        target.write(addition)
        target.flush()
        os.fsync(target.fileno())
        target.seek(0)
        after = target.read()
        if after != before + addition:
            raise ValueError('Unexpected bytes after appending the WOMD access entry')
    with entry_copy.open('xb') as stream:
        stream.write(addition)
    audit_record.update(published_path=PUBLISHED.relative_to(T5).as_posix(), prefix_bytes=len(before),
                        prefix_sha256=sha(before), appended_sha256=sha(addition), published_sha256=sha(after))
    with receipt.open('x', encoding='utf-8', newline='\n') as stream:
        json.dump(audit_record, stream, indent=2, sort_keys=True, ensure_ascii=True)
        stream.write('\n')
    print('SUPP06_EVAL_ACCESS_LOG_APPENDED', json.dumps({'append_sha256': sha(addition), 'published_sha256': sha(after),
          'access_records': 2, 'postcheck_receipt': args.postcheck_receipt}, sort_keys=True))


if __name__ == '__main__':
    main()
