"""Bind the existing installation, CPU and status scripts to the new task directory."""

from hashlib import sha256
from pathlib import Path


RECORDS = Path(__file__).resolve().parent
OLD = b'/tmp3/thsxw_wf/cl807/r4_20261130_a01'
NEW = b'/tmp3/thsxw_wf/cl807/r4_s04_a02'
SCRIPTS = {
    'install_sftp_cl807_142.sh': (
        '5a1f72d2ce7fd5d80a3827b883c3898b8976d167452bb41d4b8288f5b405727f',
        'install_cl807_s4_142.sh'),
    'start_cl807_cpu_142.sh': (
        'd6bb0c7aeb0e6b7cbbc06351a468d48e188535384b4b17514f8a0e9669def40b',
        'start_cl807_s4_cpu_142.sh'),
    'read_cl807_s3_cpu_terminal_142.sh': (
        '2451bb7df4317dbeee134d02d5525150e90f9d56ba077fead93edd61037e22e1',
        'read_cl807_s4_cpu_terminal_142.sh'),
}


for name, (expected, target) in SCRIPTS.items():
    original = (RECORDS/name).read_bytes()
    digest = sha256(original).hexdigest()
    if digest != expected or original.count(OLD) != 1:
        raise ValueError(f'{name}: unexpected digest or original directory occurrence')
    result = original.replace(OLD, NEW)
    with (RECORDS/target).open('xb') as file:
        file.write(result)
    print(f'CL807_S4_WRAPPER {target} {sha256(result).hexdigest()} source={name} source_sha256={digest} path_replacements=1')
