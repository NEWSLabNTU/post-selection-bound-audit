# CL711 split_files_cl711.py on the smoke fetch: NOT_LISTED (discipline v4 E), reason written before the rerun

- First output: records/split_smoke_out.txt — all 5 files "server NOT_LISTED MISMATCH"; stdout SHA of #3082 MATCH.
- Diagnostic (code/diag_argv.py 8f0eb17f, output records/diag_argv_out.txt): Git Bash rewrites the POSIX-looking argument
  "/mnt/disk1/thsxw/cl680_mtr_pilot/cl711/" into "C:/Program Files/Git/mnt/disk1/thsxw/cl680_mtr_pilot/cl711/" before
  Python sees it, so no server sha256sum path starts with the root and every lookup misses.  With MSYS_NO_PATHCONV=1 the
  argument arrives unchanged.
- The tool judged is my own parser of a saved server output; nothing on the server, no frozen value, no delivered file.
- Fix: no script change (split_files_cl711.py 936acc7c unchanged); rerun once on the same saved output
  raw/c5_stdout_3082.txt with MSYS_NO_PATHCONV=1 into a new directory fetched_smoke_r2.  Nothing is sent to the server.
  Both outputs are kept (fetched_smoke/ with records/split_smoke_out.txt, and fetched_smoke_r2/ with
  records/split_smoke_r2_out.txt).
