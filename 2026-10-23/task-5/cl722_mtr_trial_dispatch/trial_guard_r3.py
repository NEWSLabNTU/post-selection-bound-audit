"""Validate the CL722 GPU 0 MIG and the narrowly authorized InfoROM status."""
import re
import subprocess

from trial_stats import check_mig


INFOROM = 'WARNING: infoROM is corrupted at gpu 0000:01:00.0'
GPU0_BUS = {'0000:01:00.0', '00000000:01:00.0'}
DIAGNOSTIC = re.compile(r'\b(?:warn(?:ing)?|error|failed|corrupt(?:ed)?)\b', re.IGNORECASE)
STAMP = re.compile(r'[A-Z][a-z]{2}\s+[A-Z][a-z]{2}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2}\s+\d{4}')
GPU_UUID = r'GPU-[0-9a-f-]+'
MIG_UUID = r'MIG-[0-9a-f-]+'


def run(*args):
    return subprocess.run(args, capture_output=True, text=True, timeout=8)


def command(*args):
    observed = run(*args)
    if observed.returncode or observed.stderr.strip() or DIAGNOSTIC.search(observed.stdout):
        raise ValueError(f'{args} status={observed.returncode} stdout={observed.stdout!r} stderr={observed.stderr!r}')
    return observed.stdout


def selected_gpu_report(result):
    table = []
    diagnostics = []
    for line in result.stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        if (line.startswith(('+', '|')) and not DIAGNOSTIC.search(line)) or STAMP.fullmatch(line):
            table.append(line)
        else:
            diagnostics.append(line)
    diagnostics.extend(line.strip() for line in result.stderr.splitlines() if line.strip())
    expected_diagnostics = {0: [], 14: [INFOROM]}
    if result.returncode not in expected_diagnostics or diagnostics != expected_diagnostics[result.returncode]:
        raise ValueError(f'GPU 0 selected query status={result.returncode} diagnostics={diagnostics!r}')

    body = '\n'.join(table)
    parent = re.findall(r'^\|\s+(\d+)\s+[^|]+\|\s+(\S+)\s+\S+\s+\|', body, re.MULTILINE)
    if len(parent) != 1 or parent[0][0] != '0' or parent[0][1] not in GPU0_BUS:
        raise ValueError(f'GPU 0 selected telemetry has unexpected device/bus rows: {parent!r}')

    _, mig_header, remainder = body.partition('MIG devices:')
    mig_table, process_header, _ = remainder.partition('Processes:')
    rows = re.findall(r'^\|\s+0\s+\d+\s+\d+\s+\d+\s+\|\s+(\d+)MiB\s*/\s*(\d+)MiB\s*\|',
                      mig_table, re.MULTILINE)
    if not mig_header or not process_header or len(rows) != 1:
        raise ValueError(f'GPU 0 selected telemetry has unexpected MIG memory rows: {rows!r}')
    used, total = map(int, rows[0])
    if not (0 <= used <= total and total > 0):
        raise ValueError(f'GPU 0 MIG memory reported used={used} total={total}')
    return {'nvidia_smi_mig_total_mib': total, 'nvidia_smi_mig_used_mib': used,
            'gpu0_selected_smi': {'status': result.returncode, 'warning': diagnostics[0] if diagnostics else None}}


def require_idle_mig(required_uuid):
    fresh = command('nvidia-smi', '-L').splitlines()
    if not fresh or not fresh[0].startswith('GPU 0: '):
        raise ValueError('GPU 0 is absent from nvidia-smi -L')
    parents = re.findall(fr'UUID: ({GPU_UUID})\)', fresh[0])
    end = next((index for index, line in enumerate(fresh[1:], 1) if line.startswith('GPU ')), len(fresh))
    instances = [uuid for line in fresh[1:end] for uuid in re.findall(fr'UUID: ({MIG_UUID})\)', line)]
    if len(parents) != 1 or len(instances) != 1:
        raise ValueError(f'expected one GPU 0 parent and one MIG, observed={parents}/{instances}')
    check_mig(instances[0], required_uuid)

    fresh = command('nvidia-smi', '--query-compute-apps=gpu_uuid,pid', '--format=csv,noheader')
    for line in fresh.splitlines():
        if not line.strip():
            continue
        row = re.fullmatch(fr'\s*({GPU_UUID}|{MIG_UUID})\s*,\s*(\d+)\s*', line)
        if not row:
            raise ValueError(f'unrecognized compute process row: {line!r}')
        if row[1] in (parents[0], required_uuid):
            raise ValueError(f'GPU 0 MIG already has compute application: {line!r}')

    report = selected_gpu_report(run('nvidia-smi', '-i', '0'))
    return {'uuid': required_uuid, 'occupied': False, **report}
