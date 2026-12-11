"""Prepare the approved WOMD replica directories using the actual PC receiver."""

import hashlib
import importlib.util
import json
import shutil
import socket
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXEC = HERE.parent
sys.path.insert(0, str(EXEC))
receiver_path = EXEC / 'pc_archive_one_241_formal.py'
assert hashlib.sha256(receiver_path.read_bytes()).hexdigest() == '49ec0863ca23cf3382cf4f6dc8b9f7b5cad61a60c07eada5c86c34c523d2904c'
spec = importlib.util.spec_from_file_location('cl829_actual_formal_receiver', receiver_path)
receiver = importlib.util.module_from_spec(spec)
spec.loader.exec_module(receiver)


def main():
    ready_directory = HERE / 'receiver_ready'
    ready_directory.mkdir()
    entries = []
    for seed in (20261006, 20261007, 20261008):
        candidate = json.loads((HERE / 'candidates' / f'MTR_WOMD_S{seed}_CANDIDATE.json').read_bytes())
        replica = candidate['mtr']['replica']
        archive = Path(replica['archive_root'])
        archive.mkdir(parents=True, exist_ok=True)
        admitted = EXEC / 'checkpoint_archive' / 'womd_241'
        assert archive.resolve(strict=True) == archive and archive.is_relative_to(admitted)
        assert not list(archive.iterdir())
        assert replica['archive_host'] == socket.gethostname()
        assert receiver.protocol.sha_file(Path(receiver.protocol.__file__)) == candidate['fields']['entry_code_sha256']['value']['replica_protocol.py']
        assert callable(receiver.torch.load) and callable(receiver.mtr_runtime.component_digests)
        free = shutil.disk_usage(archive).free
        assert free >= 783998557 + 20 * (1 << 30)
        ready = {'schema': receiver.protocol.SCHEMA, 'identity': candidate['mtr']['registered_identity'],
                 'source_transport': '241', 'archive_host': socket.gethostname(), 'archive_root': str(archive),
                 'receiver_code_sha256': receiver.protocol.sha_file(receiver_path),
                 'protocol_code_sha256': receiver.protocol.sha_file(Path(receiver.protocol.__file__)),
                 'per_tensor_readback': True, 'observed_utc': datetime.now(timezone.utc).isoformat(),
                 'free_bytes': free, 'free_floor_bytes': 20 * (1 << 30),
                 'reference_checkpoint_bytes': 783998557,
                 'torch': receiver.torch.__version__, 'numpy': receiver.np.__version__,
                 'python_executable': sys.executable, 'receiver_path': str(receiver_path),
                 'component_digest_module': str(Path(receiver.mtr_runtime.__file__)),
                 'component_digest_module_sha256': receiver.protocol.sha_file(Path(receiver.mtr_runtime.__file__)),
                 'cuda_initialized': receiver.torch.cuda.is_initialized()}
        assert ready['cuda_initialized'] is False
        path = ready_directory / f'RECEIVER_READY_S{seed}.json'
        receiver.protocol.write_new(path, ready)
        entries.append({'seed': seed, 'path': str(path), 'sha256': receiver.protocol.sha_file(path),
                        'archive_root': str(archive), 'free_bytes': free})
    record = {'entries': entries, 'receiver_source': str(receiver_path),
              'receipt_transport': 'one bound file receiver per pending request in the attached execution session',
              'physical_host': socket.gethostname(), 'checkpoint_transfer_timeout_seconds': 12600,
              'ack_route': '<seed control directory>/acks', 'background_receiver_started': False}
    receiver.protocol.write_new(HERE / 'PC_RECEIVER_PREPARATION.json', record)
    print(json.dumps(record, sort_keys=True))


if __name__ == '__main__':
    main()
