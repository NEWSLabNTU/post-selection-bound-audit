"""Standalone execution of the selected WOMD seed 08; no restart loop."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone

ROOT = Path('/home/thsxw/mtr_formal_241')
PACKAGE = ROOT / 'evo_nas_cuda_recovery16'
WORK = ROOT / 'f08a0001'
PYTHON = '/home/thsxw/cl870_mtr_5090_short/venv/bin/python'
ENTRY = PACKAGE / 'entry_evo/entry_launcher.py'
GPU = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
BUS = '00000000:04:00.0'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def utc():
    return datetime.now(timezone.utc).isoformat()


def save(path, value):
    with path.open('x', encoding='utf-8') as handle:
        json.dump(value, handle, indent=2, sort_keys=True)
        handle.flush()
        os.fsync(handle.fileno())


def identity(pid):
    fields = Path('/proc', str(pid), 'stat').read_text().rsplit(')', 1)[1].split()
    return {'pid': pid, 'start_ticks': fields[19],
            'boot_id': Path('/proc/sys/kernel/random/boot_id').read_text().strip()}


def wait_for_card():
    while True:
        raw = subprocess.check_output(['nvidia-smi', '-i', GPU,
            '--query-gpu=uuid,pci.bus_id,memory.used,memory.free,utilization.gpu',
            '--format=csv,noheader,nounits'], text=True).strip()
        card = [field.strip() for field in raw.split(',')]
        if card[:2] != [GPU, BUS]:
            raise RuntimeError('Selected GPU identity differs')
        if int(card[3]) >= 22528:
            return card
        print('CL829_NAS_WAIT_GPU', utc(), raw, flush=True)
        time.sleep(60)


def complete_chain(document, output):
    sys.path.insert(0, str(PACKAGE / 'entry_evo'))
    import lineage_check
    runs = list((output / 'runs').iterdir())
    if len(runs) != 1:
        raise RuntimeError('Expected the single native run of this attempt')
    end = json.loads((runs[0] / 'run_end_record.json').read_bytes())
    fields = document['fields']
    if not (end['terminal_state'] == 'finished' and end['target_epochs'] == 40
            and end['completed_epochs'] == 40 and end['run_identity'] == fields['run_identity']['value']):
        raise RuntimeError('Native terminal is not the complete released seed')
    parents = fields['parent_roots']['value']
    if not isinstance(parents, list):
        parents = []
    lineage = output / 'RUN_LINEAGE.jsonl'
    view = lineage_check.load_bound_roots(parents + [{'root_id': end['run_identity'],
        'path': str(output), 'lineage_sha256': sha(lineage)}])
    chain = lineage_check.main_chain(view['rows'], end['last_complete_checkpoint']['checkpoint_sha256'])
    problems = view['problems'] + lineage_check.check_structure(view['rows']) + lineage_check.check_running_prefix(chain)
    if problems or [row['epoch'] for row in chain] != list(range(1, 41)):
        raise RuntimeError('Native publication chain is incomplete: ' + repr(problems))
    archive = Path(document['mtr']['replica']['path'])
    for row in chain:
        replica = archive / (Path(row['checkpoint_path']).name + '.replica')
        if not replica.is_file() or not Path(str(replica) + '.tensor_digests.json').is_file():
            raise RuntimeError('NAS replica or native readback receipt is absent: ' + str(replica))
    return {'run_end_record': end, 'chain_epochs': [row['epoch'] for row in chain],
            'nas_archive': str(archive), 'replicas_with_native_readback_receipts': len(chain)}


def run(receipt_sha):
    os.umask(0o077)
    receipt_path = PACKAGE / 'TARGET_NAS_PARSE_RECEIPT.json'
    if not re.fullmatch('[0-9a-f]{64}', receipt_sha) or sha(receipt_path) != receipt_sha:
        raise RuntimeError('The parsed three-seed receipt differs from its launch binding')
    jobs = json.loads(receipt_path.read_bytes())
    if [job['seed'] for job in jobs] != [20261006, 20261007, 20261008]:
        raise RuntimeError('The serial seed order differs')
    jobs = [job for job in jobs if job['seed'] == 20261008]
    if len(jobs) != 1 or jobs[0]['mode'] != 'train':
        raise RuntimeError('The original seed 08 train binding is absent')
    documents = []
    for job in jobs:
        config = Path(job['config']['path'])
        if sha(config) != job['config']['sha256']:
            raise RuntimeError('Bound configuration changed')
        document = json.loads(config.read_bytes())
        if Path(document['fields']['output_dir']['value']).exists():
            raise RuntimeError('Attempt output already exists')
        documents.append(document)
    WORK.mkdir(mode=0o700)
    save(WORK / 'serial_launch.json', {'observed_utc': utc(), **identity(os.getpid()),
        'script': str(Path(__file__).resolve()), 'script_sha256': sha(Path(__file__)),
        'parse_receipt_sha256': receipt_sha, 'jobs': jobs, 'gpu_uuid': GPU})
    for job, document in zip(jobs, documents):
        config = Path(job['config']['path'])
        if sha(config) != job['config']['sha256']:
            raise RuntimeError('Bound configuration changed before the next seed')
        fields = document['fields']
        run_dir = WORK / ('s' + str(job['seed']))
        card = wait_for_card()
        run_dir.mkdir(mode=0o700)
        for name in ('home', 'tmp', 'cache'):
            (run_dir / name).mkdir(mode=0o700)
        save(run_dir / 'admission.json', {'observed_utc': utc(), 'card': card,
            'source_disk_free_bytes': shutil.disk_usage(ROOT).free})
        environment = {'PATH': '/usr/local/cuda-12.8/bin:/usr/bin:/bin',
            'LD_LIBRARY_PATH': '/usr/local/cuda-12.8/lib64', 'OMP_NUM_THREADS': '1',
            'OPENBLAS_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1', 'WANDB_MODE': 'disabled'}
        for variable, name in (('HOME', 'home'), ('TMPDIR', 'tmp'), ('TMP', 'tmp'), ('TEMP', 'tmp'),
                ('XDG_CACHE_HOME', 'cache'), ('XDG_CONFIG_HOME', 'cache'), ('XDG_DATA_HOME', 'cache'),
                ('MPLCONFIGDIR', 'cache'), ('TORCH_HOME', 'cache'), ('TORCH_EXTENSIONS_DIR', 'cache'),
                ('CUDA_CACHE_PATH', 'cache')):
            environment[variable] = str(run_dir / name)
        command = [PYTHON, '-I', '-S', '-B', str(ENTRY), '--mode', job['mode'],
                   '--config', str(config), '--config-sha256', job['config']['sha256']]
        if job['mode'] == 'resume':
            origin = job['resume']
            command += ['--resume-root-id', origin['root_id'], '--resume-checkpoint', origin['checkpoint'],
                        '--resume-sha256', origin['sha256'], '--resume-run-id', origin['run_id']]
        with (run_dir / 'stdout.txt').open('xb') as out, (run_dir / 'stderr.txt').open('xb') as err:
            process = subprocess.Popen(command, cwd='/home/thsxw', env=environment,
                                       stdin=subprocess.DEVNULL, stdout=out, stderr=err)
            save(run_dir / 'launch.json', {'observed_utc': utc(), **identity(process.pid),
                'runner_pid': os.getpid(), 'run_identity': fields['run_identity']['value'],
                'config_sha256': job['config']['sha256'], 'command': command})
            print('CL829_NAS_SEED_STARTED', job['seed'], process.pid, flush=True)
            rc = process.wait()
        save(run_dir / 'exit.json', {'observed_utc': utc(), 'exit_code': rc})
        if rc:
            raise RuntimeError('Preserve failed seed without automatic restart: ' + str(job['seed']))
        while True:
            try:
                completed = complete_chain(document, Path(fields['output_dir']['value']))
                break
            except OSError as exc:
                print('CL829_NAS_FINAL_RECEIPT_WAIT', utc(), repr(exc), flush=True)
            except RuntimeError as exc:
                if not str(exc).startswith('NAS replica or native readback receipt is absent:'):
                    raise
                print('CL829_NAS_FINAL_RECEIPT_WAIT', utc(), repr(exc), flush=True)
            time.sleep(300)
        save(run_dir / 'seed_complete.json', completed)
        print('CL829_NAS_SEED_COMPLETE', job['seed'], flush=True)


if __name__ == '__main__':
    try:
        run(sys.argv[1])
    except Exception as exc:
        if WORK.is_dir() and not (WORK / 'serial_exit.json').exists():
            save(WORK / 'serial_exit.json', {'observed_utc': utc(), 'exit_code': 1, 'error': repr(exc)})
        raise
    save(WORK / 'serial_exit.json', {'observed_utc': utc(), 'exit_code': 0, 'completed_seeds': [20261008]})
