from pathlib import Path
p = Path(__file__).with_name('orphan_run.py')
t = p.read_text('utf-8')
t = t.replace("p = subprocess.Popen(line, stdout=subprocess.DEVNULL)\nwhile not (a / '20261006_01.out').exists():\n    time.sleep(.01)\n",
              "p = subprocess.Popen(line, stdout=subprocess.PIPE)\nwhile json.loads(p.stdout.readline())['step'] != '20261006':\n    pass\n")
assert 'PIPE)\nwhile' in t
p.write_text(t, 'utf-8', newline='\n')
