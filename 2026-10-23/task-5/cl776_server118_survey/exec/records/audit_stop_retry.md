# Local session scanner retry

The first scanner run failed before emitting a result. The Codex `exec_command` output returned exit code 1 and the line `[IO.File]::ReadLines` raised `The process cannot access the file ... because it is being used by another process.` The following diagnostic used PowerShell `Get-Content -Encoding UTF8 -Tail 1` on that same live log and observed one readable line. The file was an Archive and 476126 bytes at diagnosis.

`audit_stop_session_r2.ps1` differs from `audit_stop_session.ps1` only at the input loop. The same session path and tool-call tests will be used once. This scan is local audit tooling and neither run connects to a server.

```diff
-foreach ($rawLine in [IO.File]::ReadLines($SessionPath)) {
+foreach ($rawLine in (Get-Content -LiteralPath $SessionPath -Encoding UTF8)) {
```
