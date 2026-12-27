from pathlib import Path
f = Path(__file__).with_name('rehearsal_p7g_cases.py')
t = f.read_text(encoding='utf-8')
a = t.index("loose = ROOT / 'sets/unsealed'")
b = t.index("# a copy has mode 0600")
c = t.index("os.chmod(str(DONE / 'SEAL.json'), 0o444)\n") + len("os.chmod(str(DONE / 'SEAL.json'), 0o444)\n")
f.write_bytes((t[:a] + t[b:c] + t[a:b] + t[c:]).encode())
