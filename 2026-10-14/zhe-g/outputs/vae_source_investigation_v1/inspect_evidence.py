"""Read-only provenance inspection. Never import torch or execute serialized objects.

Only writes into this script's output directory. Existing research sources stay unchanged.
Archive metadata and pickle opcodes identify files, not their historical training inputs.
"""
from __future__ import annotations

import hashlib
import io
import json
from pathlib import Path
import pickletools
import zipfile

OUT = Path(__file__).resolve().parent
OLD = Path('C:/Users/12254/Documents/Codex/2026-10-07/referenced-chatgpt-conversation-this-is-an-4')
FILES = [
    OLD / 'work/nested_assets/vae_weights.pt',
    OLD / 'work/nested_assets/z_stats.pt',
    OLD / 'outputs/source_provenance_followup_v2/received/z_stats.pt',
    OLD / 'outputs/source_provenance_followup_v2/received/VAE_loss.csv',
    OLD / 'outputs/source_provenance_followup_v2/received/VAE_ego_trajs.npy',
    OLD / 'outputs/time_source_audit_v1/source/SF/train_VAE.py',
    Path('C:/Users/12254/Documents/Codex/2026-09-24/referenced-chatgpt-conversation-this-is-an-2/work/Real-Skillformer-Master/train_VAE.py'),
    *[OLD / ('outputs/source_provenance_followup_v2/' + x) for x in (
        'HISTORICAL_INPUT_BINDING.json', 'HISTORICAL_PROVENANCE_STATUS.json',
        'HISTORICAL_EVENT_AUDIT.json', 'HISTORICAL_SOURCE_PROBE.json',
        'SERVER_OLD_HISTORICAL_SOURCE_PROBE.json', 'SERVER_NEW_HISTORICAL_SOURCE_PROBE.json',
        'LOCAL_MIGRATION_FINDING.json', 'LOCAL_MIGRATION_INVENTORY.json',
        'LOCAL_WINDOWS_TRAINING_HISTORY.json', 'LOCAL_WSL_TRAINING_HISTORY.json',
        'LOCAL_WSL_MIGRATION_COMMANDS.json', 'LOCAL_OLD_BACKUP_PROBE.json',
    )],
    *[OLD / ('outputs/local_source_scope_audit_v3/' + x) for x in (
        'AUTHOR_MINI_ONLY_ATTESTATION.json', 'SOURCE_SCOPE_AUDIT.json',
        'PARENT_ARCHIVE_SOURCE_AUDIT.json', 'DOWNLOADS_ARCHIVE_SOURCE_AUDIT.json',
        'EXPLICIT_LOCAL_PROJECT_AUDIT.json',
    )],
    OLD / 'outputs/data_size_learning_curve_v1/teacher_manifest.json',
    OLD / 'outputs/data_size_learning_curve_v1/plan.json',
    OUT.parent / 'composition_run_v3_analysis/protocol/Q2_core_lock.md',
]


def fact(path: Path) -> dict:
    return {'path': path.as_posix(), 'bytes': path.stat().st_size,
            'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}


def save(name: str, value) -> None:
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def static_pickle_summary(payload: bytes) -> dict:
    # genops decodes bytecode only: it never resolves GLOBAL/REDUCE or constructs tensors.
    stream = io.BytesIO(payload)
    summaries = []
    for _ in range(8):
        start = stream.tell()
        if start >= len(payload):
            break
        strings, globals_seen, count = [], [], 0
        try:
            for opcode, value, position in pickletools.genops(stream):
                count += 1
                if opcode.name in ('UNICODE', 'BINUNICODE', 'SHORT_BINUNICODE', 'BINUNICODE8', 'STRING'):
                    strings.append(str(value))
                elif opcode.name == 'GLOBAL':
                    globals_seen.append(str(value))
            summaries.append({'start': start, 'end': stream.tell(), 'opcodes': count,
                              'strings': strings, 'globals': globals_seen})
        except Exception as error:
            summaries.append({'start': start, 'stopped': type(error).__name__,
                              'note': 'Parsing stopped at a non-pickle tail; tail not interpreted.'})
            break
    return {'pickle_streams': summaries, 'objects_deserialized': False}


def inspect_binary(path: Path) -> dict:
    result = fact(path)
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as archive:
            result['container'] = 'zip'
            result['members'] = [{'name': x.filename, 'bytes': x.file_size, 'crc32': f'{x.CRC:08x}'}
                                 for x in archive.infolist()]
            result['pickle_metadata'] = {
                x.filename: static_pickle_summary(archive.read(x))
                for x in archive.infolist() if x.filename.endswith('/data.pkl') or x.filename == 'data.pkl'
            }
    else:
        result['container'] = 'non-zip; inspect pickle opcodes without loading tensors'
        result['pickle_metadata'] = static_pickle_summary(path.read_bytes())
    result['scope'] = 'Identity and serialized names only; not evidence of historical data scope.'
    return result


def main() -> None:
    before = [fact(path) for path in FILES]
    binary = [inspect_binary(path) for path in FILES[:3]]
    save('BINARY_STATIC_INSPECTION.json', binary)
    after = [fact(path) for path in FILES]
    snapshot = {'sources': before, 'sources_unchanged_during_inspection': before == after,
                'torch_imported': False, 'pickle_objects_loaded': False,
                'training': False, 'model_forward': False, 'ssh': False,
                'raw_database_or_sealed_data_opened': False}
    save('SOURCE_SNAPSHOT.json', snapshot)
    if before != after:
        raise RuntimeError('A source changed during the inspection')
    print(json.dumps({'sources': len(before), 'binaries': len(binary),
                      'sources_unchanged': True, 'no_deserialization': True}))


if __name__ == '__main__':
    main()
