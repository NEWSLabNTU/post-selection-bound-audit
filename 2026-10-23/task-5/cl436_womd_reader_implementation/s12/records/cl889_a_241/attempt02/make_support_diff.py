"""Record the CL888/CL889 support-tool differences without running A code."""
from difflib import unified_diff
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
PAIRS = (
    ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/launch_a.py', 'cl436_womd_reader_implementation/s12/records/cl889_a_241/launch_a_cl888.py'),
    ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/dev34_comparator_r3.py', 'cl436_womd_reader_implementation/s12/records/cl889_a_241/dev34_comparator_cl888.py'),
    ('cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/extract_a_s0.py', 'cl436_womd_reader_implementation/s12/records/cl889_a_241/attempt02/extract_a_s0_cl889.py'),
    ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/prepare_a.py', 'cl436_womd_reader_implementation/s12/records/cl889_a_241/attempt02/prepare_a_cl889.py'),
)
result = []
for old, new in PAIRS:
    a = (ROOT / old).read_text(encoding='utf-8').splitlines(keepends=True)
    b = (ROOT / new).read_text(encoding='utf-8').splitlines(keepends=True)
    result.extend(unified_diff(a, b, fromfile=old, tofile=new))
old_name = 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/a_exec_common.py'
a = (ROOT / old_name).read_text(encoding='utf-8')
b = a.replace("TASK = Path('/mnt/evo/thsxw/cl436_a_dev35')",
              "TASK = Path('/mnt/evo/thsxw/cl436_a_dev35_02')")
result.extend(unified_diff(a.splitlines(keepends=True), b.splitlines(keepends=True),
                           fromfile=old_name, tofile='deployed attempt02/tools/exec/a_exec_common.py'))
guard = 'cl436_womd_reader_implementation/s12/records/cl889_a_241/attempt02/cl888_rehearsal_capacity.py'
b = (ROOT / guard).read_text(encoding='utf-8').splitlines(keepends=True)
result.extend(unified_diff([], b, fromfile='/dev/null', tofile=guard))
out = Path(__file__).with_name('SUPPORT_CHANGES_CL888_CL889.diff')
data = ''.join(result).encode('utf-8')
with out.open('xb') as f:
    f.write(data)
print(hashlib.sha256(data).hexdigest())
