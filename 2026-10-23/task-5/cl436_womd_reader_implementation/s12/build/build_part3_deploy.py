"""CL436 supplement 12, CL604: build remote/part3/TESTS_PART3.sha256, remote/r21_deploy_part3.sh (writes tests_s12b on
241 from quoted heredocs, then checks the digests) and remote/r22_launch_part3.sh (runs the launcher once). Every output
is a new file. The heredoc markers are checked not to occur in the files.
"""
import hashlib
import pathlib

S = pathlib.Path(__file__).resolve().parents[1]
P3 = S / 'remote/part3'
NAMES = ('master33_part3.sh', 'launch33_part3.sh')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def write(p, text):
    with open(str(p), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)


files = {n: (P3 / n).read_bytes() for n in NAMES}
for n, b in files.items():
    assert b.endswith(b'\n') and b'\r' not in b, n
table = ''.join('%s  %s\n' % (sha(b), n) for n, b in files.items())
write(P3 / 'TESTS_PART3.sha256', table)
files['TESTS_PART3.sha256'] = table.encode('utf-8')
parts = ['''# CL436 supplement 12, CL604: deploy dev33 part 3's master and launcher to a new directory tests_s12b on 241. Writes only
# tests_s12b (new; refuses if it exists). Starts nothing. R_OVERRIDE exists only for the local stand-in rehearsal.
# Time values (CL604 section 4): none.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -u -C
R=${R_OVERRIDE:-/home/thsxw/cl436_womd_reader}
TB=$R/tests_s12b
df -B1 --output=avail,target "$R"
test -e "$TB" && { echo "STOP: exists $TB"; exit 3; }
mkdir "$TB" || exit 3
''']
for i, (n, b) in enumerate(files.items()):
    mark = 'CL436_PART3_FILE_%d_7Q2' % i
    text = b.decode('utf-8')
    assert mark not in text
    parts.append("cat > \"$TB/%s\" <<'%s'\n%s%s\n" % (n, mark, text, mark))
parts.append('''(cd "$TB" && sha256sum -c TESTS_PART3.sha256) || { echo "STOP: digests in tests_s12b"; exit 4; }
echo "TESTS_PART3.sha256 $(sha256sum "$TB/TESTS_PART3.sha256" | cut -c1-64)"
echo "deployed $(date -Ins)"
''')
write(S / 'remote/r21_deploy_part3.sh', ''.join(parts))
write(S / 'remote/r22_launch_part3.sh', '''# CL436 supplement 12, CL604: run launch33_part3.sh once. It starts master33_part3.sh only if every one of its checks
# passes; otherwise it prints NOT STARTED and exits 3. No retry. R_OVERRIDE and PY_OVERRIDE exist only for the local
# stand-in rehearsal. Time values (CL604 section 4): none here; the launcher's 'sleep 12' is explained in the launcher.
R=${R_OVERRIDE:-/home/thsxw/cl436_womd_reader}
PY=${PY_OVERRIDE:-/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python}
bash "$R/tests_s12b/launch33_part3.sh" "$R" "$PY"
echo "launcher rc $?"
''')
for p in (P3 / 'TESTS_PART3.sha256', S / 'remote/r21_deploy_part3.sh', S / 'remote/r22_launch_part3.sh'):
    print(p.relative_to(S).as_posix(), sha(p.read_bytes()))
for n in NAMES:
    print('remote/part3/' + n, sha(files[n]))
