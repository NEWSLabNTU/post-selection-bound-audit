from pathlib import Path
p = Path(__file__).with_name('mut') / 'code/common41.py'; t = p.read_text('utf-8')
a = "    pin = put(new, data)\n    os.rename(new, path)\n"; assert t.count(a) == 1
p.write_text(t.replace(a, "    pin = put(path, data)\n"), 'utf-8', newline='\n')
