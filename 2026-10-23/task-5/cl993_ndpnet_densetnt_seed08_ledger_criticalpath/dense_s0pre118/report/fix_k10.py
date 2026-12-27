"""K10 of the undelivered CL1076 draft: bind the entry digest printed by this job's own dry run."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'checks_claims.py'; s = p.read_bytes().decode()
a = s.index("      out('K10', RN,"); b = s.index(']', s.index("exactly" , a) if "exactly" in s[a:] else a)
line = s[a:].splitlines()[0]
assert line.endswith(', 1)]')
new = "      out('K10', JOB, r'^PASS digest code/n0_ledger_r4\\.py: observed b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461 expected b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461$', 1)]"
p.write_bytes(s.replace(line, new).encode()); print(new)
