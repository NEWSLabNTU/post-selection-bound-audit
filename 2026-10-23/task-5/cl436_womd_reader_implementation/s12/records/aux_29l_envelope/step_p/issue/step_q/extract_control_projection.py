"""Copy the verified control-only selector from the accepted AutoBot 29L bundle."""
import ast
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
bundle = (HERE.parents[2] / 'worker_ab.py').read_bytes()
if sha256(bundle).hexdigest() != '9a1bb060cf9adb536d5907cfb0904ee714d2bf844af212ca58c28a722eb6f3cb':
    raise ValueError('reference-bundle')
name, program, pin = next(item for item in ast.literal_eval(bundle.split(b'\n', 1)[0][8:].decode())
                          if item[0] == 'receipt_projection')
if pin != 'c99d8c3b57f2f926c095613b33b8c0e77bd8b5e048fd1b6d79e9607873919f2f' or sha256(program).hexdigest() != pin:
    raise ValueError('control-selector')
with (HERE / (name + '.py')).open('xb') as out:
    out.write(program)
print(name + '.py', pin)
