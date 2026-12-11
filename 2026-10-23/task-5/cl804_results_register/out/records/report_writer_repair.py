from pathlib import Path
p=Path(__file__).resolve().with_name("finalize_report.py")
raw=p.read_bytes()
raw.decode("utf8")
with p.with_name("finalize_report_utf8.py").open("xb") as f:
    f.write(b"# -*- coding: utf-8 -*-\n"+raw)
with p.with_name("report_writer_diagnostic.txt").open("x",encoding="utf8") as f:
    f.write("First invocation exit 1 (Python 3.9.13): SyntaxError: Non-UTF-8 code starting with '\\xe5' in finalize_report.py on line 47, but no encoding declared. The bytes decode in full as UTF-8. The revised writer adds the explicit UTF-8 coding cookie only; no draft report had been emitted.\n")

