$ErrorActionPreference='Stop'
Get-Content -LiteralPath 'D:/Codex/2026-10-23/task-5/cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/mutex29j.py' -Encoding utf8 -First 100; Select-String -LiteralPath 'D:/Codex/2026-10-23/task-5/cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py' -Pattern '^(import |from )' -Encoding utf8|ForEach-Object {$_.Line}
