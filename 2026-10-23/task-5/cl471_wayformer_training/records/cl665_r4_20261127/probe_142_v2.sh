#!/usr/bin/env bash
set -eu
gpu_xml=$(nvidia-smi -q -x)
gpu_time=$(date -Iseconds)
export CL665_GPU_XML="$gpu_xml" CL665_GPU_TIME="$gpu_time"
exec /home/thsxw/cl464/venv310/bin/python -B -I -S - <<'CL665_PY'
import ast
import base64
import hashlib
import importlib.machinery
import importlib.metadata
import json
import os
from pathlib import Path, PurePosixPath
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = Path('/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch')
SRC = ROOT.parent
PURELIB = Path('/home/thsxw/cl464/venv310/lib/python3.10/site-packages')
ENTRY = '/home/thsxw/wf_train/entry'
RELPATHS = """setup.py
unitraj/configs/config.yaml
unitraj/configs/method/MTR.yaml
unitraj/datasets/MTR_dataset.py
unitraj/datasets/__init__.py
unitraj/datasets/base_dataset.py
unitraj/models/__init__.py
unitraj/models/mtr/MTR.py
unitraj/models/mtr/MTR_utils.py
unitraj/models/mtr/__init__.py
unitraj/models/mtr/loss_utils.py
unitraj/models/mtr/motion_utils.py
unitraj/models/mtr/ops/__init__.py
unitraj/models/mtr/ops/attention/__init__.py
unitraj/models/mtr/ops/attention/attention_utils.py
unitraj/models/mtr/ops/attention/attention_utils_v2.py
unitraj/models/mtr/ops/attention/src/attention_api.cpp
unitraj/models/mtr/ops/attention/src/attention_func.cpp
unitraj/models/mtr/ops/attention/src/attention_func.h
unitraj/models/mtr/ops/attention/src/attention_func_v2.cpp
unitraj/models/mtr/ops/attention/src/attention_func_v2.h
unitraj/models/mtr/ops/attention/src/attention_value_computation_kernel.cu
unitraj/models/mtr/ops/attention/src/attention_value_computation_kernel_v2.cu
unitraj/models/mtr/ops/attention/src/attention_weight_computation_kernel.cu
unitraj/models/mtr/ops/attention/src/attention_weight_computation_kernel_v2.cu
unitraj/models/mtr/ops/knn/__init__.py
unitraj/models/mtr/ops/knn/knn_utils.py
unitraj/models/mtr/ops/knn/src/knn.cpp
unitraj/models/mtr/ops/knn/src/knn_api.cpp
unitraj/models/mtr/ops/knn/src/knn_gpu.cu
unitraj/models/mtr/ops/knn/src/knn_gpu.h
unitraj/models/mtr/transformer/__init__.py
unitraj/models/mtr/transformer/multi_head_attention.py
unitraj/models/mtr/transformer/multi_head_attention_local.py
unitraj/models/mtr/transformer/position_encoding_utils.py
unitraj/models/mtr/transformer/transformer_decoder_layer.py
unitraj/models/mtr/transformer/transformer_encoder_layer.py
unitraj/train.py
unitraj/utils/utils.py""".splitlines()
FIXTURES = {'unitraj/datasets/base_dataset.py',
            'unitraj/models/mtr/transformer/position_encoding_utils.py'}

def output(key, obj):
    print(key + ' ' + json.dumps(obj, ensure_ascii=True), flush=True)

xml = ET.fromstring(os.environ['CL665_GPU_XML'])
owner_pids = {int(x) for x in subprocess.check_output(
    ['ps', '-u', str(os.getuid()), '-o', 'pid='], text=True).split()}
gpus = []
for gpu in xml.findall('./gpu'):
    processes = gpu.find('processes')
    pid_rows = [] if processes is None else processes.findall('process_info')
    own = sorted({int(row.findtext('pid')) for row in pid_rows
                  if int(row.findtext('pid')) in owner_pids})
    gpus.append(dict(id=gpu.get('id'), uuid=gpu.findtext('uuid'),
                     model=gpu.findtext('product_name'),
                     total=gpu.findtext('fb_memory_usage/total'),
                     used=gpu.findtext('fb_memory_usage/used'),
                     own_pids=own, processes_xml_present=processes is not None))
output('GPU', dict(time=os.environ['CL665_GPU_TIME'],
                   driver_timestamp=xml.findtext('timestamp'),
                   reported_attached_gpus=xml.findtext('attached_gpus'), gpus=gpus))

# Reproduce the declared entry search paths, with the root inserted as in the entry.
# Use the training binary without running site hooks or importing either package.
paths = [str(ROOT), ENTRY, str(SRC / 'MetaDrive'), str(SRC / 'ScenarioNet'),
         *sys.path, str(PURELIB)]
def describe(spec):
    if spec is None:
        return None
    return dict(origin=spec.origin,
                locations=[str(Path(p).resolve()) for p in spec.submodule_search_locations or []])

unitraj = describe(importlib.machinery.PathFinder.find_spec('unitraj', paths))
scenario = describe(importlib.machinery.PathFinder.find_spec('scenarionet', paths))
output('RESOLUTION', dict(executable=sys.executable, root=str(ROOT),
                          root_exists=ROOT.is_dir(), root_real=str(ROOT.resolve()),
                          paths=paths, unitraj=unitraj, scenarionet=scenario,
                          target_imported=any(name in sys.modules for name in ('unitraj', 'scenarionet'))))

target = Path('/tmp3/thsxw_wf')
output('DIRECTORIES', sorted(p.name for p in target.iterdir() if p.is_dir()))
output('DF', subprocess.check_output(['df', '-P', '/tmp3'], text=True).splitlines()[-1])

expected_location = str(ROOT / 'unitraj')
if (unitraj and unitraj['locations'] == [expected_location]
        and ROOT.resolve() == ROOT):
    for rel in RELPATHS:
        relative = PurePosixPath(rel)
        if relative.is_absolute() or '..' in relative.parts:
            raise ValueError(f'invalid manifest path: {rel}')
        path = (ROOT / rel).resolve()
        row = dict(path=rel, sha256=None)
        if not path.is_relative_to(ROOT):
            row['reason'] = 'resolves outside bound tree'
        elif not path.is_file():
            row['reason'] = 'file absent'
        else:
            with path.open('rb') as source:
                digest = hashlib.sha256()
                for block in iter(lambda: source.read(1 << 20), b''):
                    digest.update(block)
            row['sha256'] = digest.hexdigest()
        output('SHA', row)
        if rel in FIXTURES and row['sha256'] is not None:
            output('FIXTURE', dict(path=rel, bytes_b64=base64.b64encode(path.read_bytes()).decode('ascii')))

if scenario and len(scenario['locations']) == 1:
    package = Path(scenario['locations'][0])
    allowed_packages = {SRC / 'ScenarioNet' / 'scenarionet', PURELIB / 'scenarionet'}
    if package not in allowed_packages:
        output('SCENARIO_VERSION', dict(version=None, reason='unexpected package location'))
    else:
        # Probe exact metadata names for the recorded ScenarioNet distribution.
        version = None
        metadata_source = None
        metadata_roots = (package.parent, PURELIB)
        metadata_names = ('scenarionet.egg-info', 'ScenarioNet.egg-info',
                          'scenarionet-0.0.1.dist-info', 'scenarionet-0.0.1-py3.10.egg-info')
        for directory in (root / name for root in metadata_roots for name in metadata_names):
            if directory.is_dir() and directory.resolve() == directory:
                dist = importlib.metadata.PathDistribution(directory)
                if dist.metadata.get('Name', '').lower() == 'scenarionet':
                    version = dist.version
                    metadata_source = str(directory)
                    break
        if version is None:
            initializer = package / '__init__.py'
            if initializer.is_file() and initializer.resolve() == initializer:
                source = ast.parse(initializer.read_bytes())
                for node in source.body:
                    if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant):
                        if any(isinstance(t, ast.Name) and t.id == '__version__' for t in node.targets):
                            version = node.value.value
                            metadata_source = str(initializer)
        output('SCENARIO_VERSION', dict(version=version, metadata_source=metadata_source))
        converter = package / 'converter'
        sources = []
        if converter.is_dir() and converter.resolve().is_relative_to(package):
            for file in sorted(converter.rglob('*.py')):
                if not file.resolve().is_relative_to(package):
                    continue
                rel = file.relative_to(package)
                if any('nuplan' in part.lower() for part in rel.parts):
                    sources.append(str(file))
                    output('SOURCE', dict(file=str(file),
                                          lines=file.read_text(encoding='utf-8').splitlines()))
        output('NU_PLAN_SOURCES', sources)
CL665_PY
