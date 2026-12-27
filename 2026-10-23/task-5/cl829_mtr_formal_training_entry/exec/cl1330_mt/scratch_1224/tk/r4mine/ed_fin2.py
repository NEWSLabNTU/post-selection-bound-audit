from pathlib import Path
p = Path(__file__).resolve().parent / 'finish.sh'
t = p.read_text('utf-8')
t = t.replace('wc -l two_W.jsonl $R/full/base_V.jsonl $R/full/base_W.jsonl', "$PY prog/join.py base.jsonl $R/full/base_W.jsonl tail_W_0.jsonl tail_W_1.jsonl base_W.jsonl | tee $O/joined.txt; grep -q 'missing 0' $O/joined.txt || exit 1\nwc -l two_W.jsonl $R/full/base_V.jsonl base_W.jsonl")
t = t.replace('$R/full/base_W.jsonl > ', 'base_W.jsonl > ').replace('two.jsonl $R/full/base_W.jsonl two_W', 'two.jsonl base_W.jsonl two_W')
p.write_text(t, 'utf-8', newline='\n')
