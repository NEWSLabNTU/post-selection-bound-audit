# Local basic-check instrumentation correction

The first local run exited 1 at the final public ssh-keygen call. Windows supplied
the subprocess audit event with executable=None and the real command line in argv;
the test-only audit hook converted None to the string "None" and rejected it.
No SSH or socket connection occurred. The five loop fixtures had produced their
expected artifacts, but that failed run is not reported as a completed check suite.

The second local run reached the actual outer transport substitute, but its test
assertion compared byte-decoded CRLF payload text to Path.read_text's newline-
normalized text. It rejected that representation difference before recording the
boundary. The comparison now uses read_bytes().decode('utf-8'), exactly as the
unchanged payload builder does. No runtime payload or source newline was changed.

Only basic_checks.py's test audit-hook extraction was corrected to use argv when
executable is None, retaining the exact ssh-keygen-only allowlist. No runtime source,
scope/count validator, scientific algorithm or safety code changed after that run.
freeze_candidate.py's artifact-selection filter also excludes retained local-run
history and pending files when recording the final manifest. Original manifest,
pending templates, diff and raw failed logs are retained, not overwritten.

Original runs: local_run_01/ and local_run_02/ (EXIT.json and raw stderr.bin);
tests: local_checks_01/ and local_checks_02/. Their manifests are in assembly_history/.
Final run: local_run/EXIT.json, stdout.bin, stderr.bin; tests: local_checks/RESULT.json.
These are local fixtures, never native Linux/SDK validation or server authorization.
