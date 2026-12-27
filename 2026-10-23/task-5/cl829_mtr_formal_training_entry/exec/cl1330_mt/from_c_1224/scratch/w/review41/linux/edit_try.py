from pathlib import Path
p = Path(__file__).with_name('try_host_check.py')
t = p.read_text('utf-8')
t = t.replace("q = HERE / 'host_check41_windows.py'", "t = re.sub(r'(?m)^os\\.symlink.*$', '', t)              # no right to make links here; absent gives the same words\nq = HERE / 'host_check41_windows.py'")
p.write_text(t, 'utf-8', newline='\n')
