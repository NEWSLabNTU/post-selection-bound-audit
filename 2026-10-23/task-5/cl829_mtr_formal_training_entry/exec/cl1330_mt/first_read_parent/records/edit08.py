from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'rehearsal/direct41.py'
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, a
    t = t.replace(a, b)
sub("What the formal entry wrote must be the same bytes. Test only; one process per seed, as the entry does.\n",
    "What the formal entry wrote must be the same bytes. Test only; one process per seed and one thread per library, as the entry does: with\n"
    "more threads the matrix product of the 20,000 means splits otherwise and ends of intervals move in the last digit (records/diag05.txt).\n")
sub("import math\nimport subprocess\n", "import math\nimport os\nimport subprocess\n")
sub("SEEDS = (20261006, 20261007, 20261008)\n", "SEEDS = (20261006, 20261007, 20261008)\nONE = dict(os.environ, **{k: '1' for k in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS')})\n")
sub("str(s), name]) for s in SEEDS]", "str(s), name], env=ONE) for s in SEEDS]")
sub("out + '/' + name]).returncode == 0", "out + '/' + name], env=ONE).returncode == 0")
p.write_text(t, 'utf-8', newline='\n')
print('ok')
