\"\"\"Remove the executor-added CPU-trace exclusion to permit the authorised concurrent CPU run.\"\"\"

from hashlib import sha256
from pathlib import Path

records = Path(__file__).resolve().parent
source = records/'start_cl788_s4_certificate_142.sh'
target = records/'start_cl788_s4_certificate_r2_142.sh'
original = source.read_bytes()
expected = '873405ca6515225e584b12530751f02ff1236fbd2f19efa4230ab4f5ad9d3cfb'
if sha256(original).hexdigest() != expected:
    raise ValueError('original certificate wrapper digest differs')
line = b\"need(not (wave/'records/cpu_exec_01').exists(), 'the new CL807 CPU trace path exists')\\n\"
if original.count(line) != 1:
    raise ValueError('expected the single executor-added CPU trace exclusion')
revised = original.replace(line,b'')
with target.open('xb') as file:
    file.write(revised)
print('CL788_S4_WRAPPER_R2',target.name,sha256(revised).hexdigest(),'deleted_lines=1')
