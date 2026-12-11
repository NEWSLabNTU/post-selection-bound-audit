from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys

here = Path(__file__).resolve().parent
root = Path(sys.argv[1])
pkg = Path(sys.argv[2])
installer = (pkg/'install_watch5_241.sh').read_bytes()
pins = json.loads((pkg/'SCRIPT_SHA256.json').read_bytes())
assert len(pins) == 4
def sha(b):
    return hashlib.sha256(b).hexdigest()
def embedded(delimiter, data):
    assert installer.count(b"<<'"+delimiter+b"'\n"+data+delimiter+b'\n') == 1
for rel,digest in pins.items():
    data = (pkg/'scripts'/rel).read_bytes()
    original = (root/'241'/rel).read_bytes()
    assert digest == sha(data)
    assert installer.count(data) == 1
    assert (digest+'  scripts/'+rel).encode() in installer
    assert data.split(b'echo "=== 3 space',1)[1] == original.split(b'echo "=== 3 space',1)[1]
    subprocess.run(['bash','-n'],input=data,check=True)
    gpu = data.decode().split('idx=1; want=',1)[1].split('echo "=== 3 space',1)[0]
    gpu = 'idx=1; want='+gpu
    fixture = """set -u
nvidia-smi() {
    case "$*" in
        *pci.bus_id*) echo "$test_bus" ;;
        *memory.used*) echo "$test_used" ;;
        *memory.total*) echo 32607 ;;
    esac
}
"""
    for bus,used,rc,token in [('00000000:04:00.0','001',0,'reason=qualified'),
                              ('00000000:04:00.0','20000',0,'reason=none_qualified'),
                              ('00000000:04:00.0','N/A',3,'STOP: invalid GPU memory'),
                              ('wrong','N/A',3,'STOP: card 1 is on bus')]:
        result=subprocess.run(['bash','-c',fixture+'test_bus=$1; test_used=$2\n'+gpu,'case',bus,used],capture_output=True,text=True)
        assert result.returncode==rc and token in result.stdout, (rel,result)
    print('PASS',rel,'payload tail identical; SHA, syntax and four GPU cases verified')
for name,delim in [('watch_241_v5r3.py',b'CL612_WATCH_EOF'),('SCRIPT_SHA256.json',b'CL612_PINS_EOF')]:
    data=((here if name.endswith('.py') else pkg)/name).read_bytes()
    embedded(delim,data)
    assert (sha(data)+'  '+name).encode() in installer
subprocess.run(['bash','-n'],input=installer,check=True)
print('PASS installer',sha(installer))
