"""Reuse exactly the SSH prefix recorded by successful split registration v1."""
import server_preflight_v1 as preflight

preflight.SSH = [
    'ssh.exe', '-o', 'BatchMode=yes', '-i', r'C:\Users\12254\.ssh\id_ed25519',
    'thsxw@10.4.42.243',
]

if __name__ == '__main__':
    raise SystemExit(preflight.main())
