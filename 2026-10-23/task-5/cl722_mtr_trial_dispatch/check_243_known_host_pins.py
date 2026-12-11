"""Report whether the specifically named local trust stores contain a 243 pin."""
import os
import subprocess
from pathlib import Path

from relay_transfer import ORIGINAL_243


def main():
    program_data = Path(os.environ.get('ProgramData', r'C:\ProgramData'))
    candidates = (('wrapper', ORIGINAL_243), ('standard_user', Path.home() / '.ssh' / 'known_hosts'),
                  ('standard_system', program_data / 'ssh' / 'ssh_known_hosts'),
                  ('standard_system_2', program_data / 'ssh' / 'ssh_known_hosts2'))
    for label, path in candidates:
        if not path.is_file():
            print(f'{label} present=False matching_243_pin=False')
            continue
        found = subprocess.run(['ssh-keygen', '-F', '10.4.42.243', '-f', str(path)],
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=10)
        if found.returncode not in (0, 1):
            raise RuntimeError(f'{label} ssh-keygen returned {found.returncode}')
        keys = [line for line in found.stdout.splitlines() if line and not line.startswith(b'#')]
        print(f'{label} present=True matching_243_pin={bool(keys)} key_count={len(keys)}')
        if keys:
            fingerprints = subprocess.run(['ssh-keygen', '-l', '-E', 'sha256', '-f', '-'],
                                          input=b'\n'.join(keys) + b'\n', capture_output=True,
                                          check=True, timeout=10).stdout.decode('utf-8')
            for row in fingerprints.splitlines():
                print(f'{label} fingerprint={row.split()[1]} type={row.split()[-1]}')


if __name__ == '__main__':
    main()
