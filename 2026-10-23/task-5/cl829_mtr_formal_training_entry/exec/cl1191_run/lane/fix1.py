from pathlib import Path
p = Path("move_133.py"); s = p.read_text(encoding="utf-8")
a = '''            if word == "LATE" and not sent:
                return end(3, why, ": report")
'''
assert s.count(a) == 1; s = s.replace(a, "")      # late: wait on; at the limit of 241 BACK gives held rows back
p.write_bytes(s.encode("utf-8"))
p = Path("share_241.py"); s = p.read_text(encoding="utf-8")
a = '''" S08_ROWS_LIMIT " in x for x in run)):'''; assert s.count(a) == 1
s = s.replace(a, '''" S08_ROWS_LIMIT " in x for x in run) or waited(reading, run) > c["rows_limit_s"] - 300):''')
a = '''def place(doc, reading, c):'''
s = s.replace(a, '''def waited(reading, run):
    """Seconds since the check of seed 08 passed, by the clock of this host."""
    t = next(x for x in run if " S08_CHECK_PASS " in x).split(" ")[0]
    return int(re.search(r"^NOW08 (\\d+)", reading, re.M).group(1)) - datetime.strptime(t.replace("+08:00", "+0800"), "%Y-%m-%dT%H:%M:%S%z").timestamp()


''' + a)
s = s.replace("import os\nimport subprocess\nimport sys\nimport time\n", "import os\nimport re\nimport subprocess\nimport sys\nimport time\nfrom datetime import datetime\n").replace("the run still waits for rows and no list is there", "the run still waits for rows with at least 5 min left and no list is there")
p.write_bytes(s.encode("utf-8"))
