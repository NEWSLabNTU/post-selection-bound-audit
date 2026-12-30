"""Isolated audit-tool diagnostic. No project imports or test run."""
from pathlib import Path
import sys

probe = Path(__file__).resolve().parent / 'records' / 'audit_probe'
def raw(event, args):
    if event == 'open':
        frame = sys._getframe(1)
        print(repr(args), frame.f_code.co_name, frame.f_lineno, flush=True)

sys.addaudithook(raw)
print('one Path.open xb')
with probe.open('xb') as stream:
    print(stream.write(b'fixture'))
print('one Path.open rb')
with probe.open('rb') as stream:
    print(stream.read())
