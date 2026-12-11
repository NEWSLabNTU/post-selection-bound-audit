"""Compare effective local SSH settings without opening an SSH connection."""
import hashlib
import subprocess

import relay_transfer as relay


ADDRESS, KNOWN_HOSTS = relay.HOSTS['source']
ORIGINAL = ['ssh', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o',
            f'UserKnownHostsFile={KNOWN_HOSTS}', '-o', 'PasswordAuthentication=no', '-o', 'ConnectTimeout=15',
            '-o', 'ServerAliveInterval=15', '-o', 'ServerAliveCountMax=4', f'thsxw@{ADDRESS}']
TRUST_FIELDS = ('hostname', 'hostkeyalias', 'hostkeyalgorithms', 'userknownhostsfile', 'globalknownhostsfile',
                'knownhostscommand', 'proxycommand', 'proxyjump', 'stricthostkeychecking')
PRIVATE_SETTINGS = {'knownhostscommand', 'proxycommand', 'proxyjump'}


def config(argv):
    completed = subprocess.run([argv[0], '-G', *argv[1:]], capture_output=True, text=True, timeout=20)
    if completed.returncode:
        raise RuntimeError(f'ssh -G rc={completed.returncode}: {completed.stderr}')
    return dict(line.partition(' ')[::2] for line in completed.stdout.splitlines() if ' ' in line)


def safe(field, value):
    if field in PRIVATE_SETTINGS and value not in ('absent', 'none'):
        return 'configured sha256=' + hashlib.sha256(value.encode()).hexdigest()
    return value


def main():
    direct = relay.command('source', 'source', '0.h5', '0' * 32, 0, 256)[:-1]
    baseline, comparison = config(ORIGINAL), config(direct)
    print(f'expected wrapper host={ADDRESS} declared per-wrapper host-key file exists={KNOWN_HOSTS.is_file()}')
    for field in TRUST_FIELDS:
        old = baseline.get(field, 'absent')
        new = comparison.get(field, 'absent')
        print(f'{field} wrapper={safe(field, old)} relay={safe(field, new)} equal={old == new}')


if __name__ == '__main__':
    main()
