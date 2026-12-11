set -eu
base=/home/thsxw/cl131/cl887_flip_overlap/cl949
cd "$base"
sha256sum -c <<'HASHES'
7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6  displacement.py
2e6e55c29c282ad94aaed242000a0adba51106df90a8cc492b478495e7a1551f  prelabel.py
9e8d8509fe1a2ce113c4a19d32494961c78ff00ee3af970def61c94c6152e6ba  postlabel.py
9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e  bands.py
b43d4bbc3e4581b08c3b70d20a8fecce52c27c757343a15f678189ce6e4d6f53  run_r1.py
00d8b15f0d658b122447d6b03998dc48e2ef68c5244dcd224d495dc3bef9c341  PER_WINDOW_s20261006.csv
a5ced2feb484be1c4e32a3933c5810d31070fbc51303e1f22c8eaf6d58af2ade  PER_WINDOW_s20261007.csv
1d36c4ffb6e695a8a481876b904fca2fc01f267b6f126550baf4a1f80d75b517  PER_WINDOW_s20261008.csv
8b54d3c53cae9e82c4dccdb561e7d90cc6fe83394b92523db576c54442ab9b88  WINDOWS_CL891.csv
964f38de99f92ded95f75e06a20abc04fa6bc73b4616a5119b1dde221155cff8  RESULTS_CL900.json
HASHES
if test -e "$base/r1.rc"; then printf 'R1 already has a receipt\n' >&2; exit 2; fi
out="$base/r1_only"
mkdir "$out"
cat > "$out/run.sh" <<'RUN'
set -u
out="$1"
export CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
date -Iseconds > "$out/started"
/usr/bin/time -v -o "$out/r1.time" nice -n 19 /usr/bin/python3 -B run_r1.py > "$out/R1.json" 2> "$out/r1.stderr"
rc=$?
printf '%s\n' "$rc" > "$out/r1.rc"
date -Iseconds > "$out/done"
exit "$rc"
RUN
nohup bash "$out/run.sh" "$out" > "$out/runner.log" 2>&1 < /dev/null &
printf '%s\n' "$!" > "$out/supervisor.pid"
printf 'started R1 supervisor pid %s\n' "$!"
