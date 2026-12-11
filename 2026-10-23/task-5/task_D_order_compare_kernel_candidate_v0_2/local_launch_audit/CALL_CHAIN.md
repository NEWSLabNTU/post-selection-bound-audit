# Local static launch audit

This audit ran one local public `ssh-keygen -F` lookup. It did not call the validation entry, its transport, SSH, or any case. No stub entry invocation was needed or performed. All paths below refer to existing frozen files unless explicitly marked audit output. No private identity file was read.

## Actual paths and command

R = `D:\Codex\2026-10-23\task-5\task_D_order_compare_kernel_candidate_v0_2`
P = `R\launch_prep_02`
Local Python = `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`, Python 3.9.13, default text encoding cp936.

Prepared command: Python `-B -S P\prepared_wrapper.py --execute`.

The wrapper constructs this actual entry command using `sys.executable`:

```
Python -B -S R\validation_entry.py
  --approval P\APPROVAL_ASCII.json
  --transport P\TRANSPORT_ASCII.json
  --output R\execution_02\cases
```

The interpreter is not changed by the wrapper. `PREPARED_COMMAND.json` describes this command but is not read by the wrapper. `RELAUNCH_AUTHORIZATION.json` is retained authorization evidence; the wrapper and entry do not load it. The entry loads `APPROVAL_ASCII.json`.

## Actual execution order, encodings and boundaries

1. `prepared_wrapper.py:40-52`: parse `--execute`; reject an existing `R\execution_02`; build entry argv; create that directory. `execution_02` currently exists from the stopped second run, so invoking the unchanged wrapper now would stop at line47 before entry creation. This audit did not invoke it.
2. `prepared_wrapper.py:54-57`: `subprocess.Popen` with argv list, cwd R, stdin DEVNULL, stdout/stderr binary PIPE, close_fds=True, Windows CREATE_NO_WINDOW. `communicate(timeout=615)`. There is no TimeoutExpired handler in this frozen wrapper; normal byte-output persistence and SUMMARY are after communicate.
3. Entry startup imports only its local stdlib helper modules. `validation_entry.py:131-135`: parse three paths; read R/FILES.json as bytes; compute SHA256. Read approval with `Path.read_text()` using local cp936, then json.loads. The current approval is ASCII-only, including escaped Chinese strings.
4. `contract.approval:107-113`: require approved/server_execution_approved true; exact manifest_sha256 and entry=validation_v1_v8; exact nine CASES list. Those are the function's actual checked fields. It does not consume the separate relaunch evidence file.
5. `validation_entry.verify_files:25-29`: for all41 manifest file entries, reject absolute/traversal paths and compare each raw byte SHA256. R/FILES.json is bound through the approval object's manifest_sha256. No additional source implementation is substituted.
6. `validation_entry.py:136-143`: read transport with default cp936 then json.loads; reject an existing output cases directory; create output and case directories; enforce whole-round540-second new-case start limit; call payload and write the resulting raw bytes to the case's stdin.py.
7. `prepare_stdin.payload:18-34` executes BEFORE ssh_argv. It rechecks approval, uses bundle() to read contract.py, protocol.py, linux_kernel.py, cases.py, v0_basis.py and remote.py as raw bytes decoded UTF-8, hashes their re-encoded UTF-8 content, embeds sources and loading order via repr, and returns UTF-8 header bytes. The generated source will verify its embedded sources and call remote.remote_case on the server only if transport runs. This audit did not generate or execute a new payload. The existing second-run V1 payload is69538 bytes, SHA11eb9535edab83d6569578b2d0d1b92be4b0e35f34364a0a1d6801ac8d8c8aa8.
8. `validation_entry.py:145`: Python evaluates ssh_argv(config, PYTHON+' -B -I -S -') before entering transport(). `ssh_argv:32-47` first checks fixed host and fingerprint strings, then runs the local public query below with capture_output=True, timeout=2, check=True. `.stdout.decode()` uses UTF-8, independently of cp936 JSON file reads.

```
ssh-keygen -F 10.4.42.243 -f C:\Users\12254\.ssh\known_hosts
```

Resolved executable: `C:\Windows\System32\OpenSSH\ssh-keygen.exe`.

9. `ssh_argv:38-44`: skip empty and '#' lines; split each remaining line; require exactly3 fields AND fields[1]=='ssh-ed25519' for EVERY returned matching record; compute each key fingerprint; finally require nonempty fingerprints with set exactly equal to the bound ed25519 fingerprint. Current lookup has a matching ed25519 first, then RSA, then ECDSA. The second record triggers line42's type operand. The final fingerprint-set test and returned SSH argv are not reached for this current input.
10. Only if ssh_argv returns, the following argv would be supplied to transport; this command was not started by this audit or execution_02:

```
ssh -T -o BatchMode=yes -o StrictHostKeyChecking=yes
 -o HostKeyAlgorithms=ssh-ed25519 -o ConnectTimeout=5
 -o UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts
 -i C:\Users\12254\.ssh\id_ed25519
 thsxw@10.4.42.243
 "/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -"
```

Local resolution of ssh is `C:\Windows\System32\OpenSSH\ssh.exe`; no invocation occurred. The private key is an argv path reference only. HostKeyAlgorithms constrains the would-be SSH connection, while the preceding Python parser separately processes all matching public records.

11. `transport:55-62` wraps `_transport:65-108`. Only _transport's Popen would create the actual local SSH process. It uses binary stdin/out/err, close_fds and CREATE_NO_WINDOW; a writer thread sends payload bytes and closes stdin; two readers use read1(32768) with queue max16. Receiver consumes raw bytes, JSON frames and base64 files. It bounds wire48MiB, line96KiB,4 fixed filenames,8MiB/file and32MiB total; stderr256KiB. A complete final frame and actual lengths/SHA are required.
12. Transport's ordinary deadline is57seconds plus bounded process wait up to58seconds. V7_DISCONNECT is the only branch terminating its exact local SSH handle after20seconds and verified readiness. Entry then waits disconnected until50seconds and runs one precise scope query through the same ssh_argv. No branch was reached here. Scope/readiness/result semantics remain unobserved by this audit.
13. `main:146-151` catches TransportFailure only. An exception while evaluating ssh_argv is a plain ValueError outside transport(), so raw per-case transport receipt files are not generated. The entry exception exits to the wrapper; the wrapper successfully captures its raw stdout/stderr and exit1. This matches execution_02's four existing evidence files.
14. Normal wrapper persistence uses byte writes for entry.stdout/stderr and explicit ASCII for SUMMARY.json. Entry's JSON receipt write_text calls use default cp936 but json.dumps defaults ensure_ascii=True; raw payload, stdout/stderr and received report files use write_bytes. Query response `.decode()` uses UTF-8. No text conversion is applied to payload or raw stream bytes.

## Current public lookup result

Three matching records; each has exactly3 fields, no marker, no trailing comment. Key types in order: ssh-ed25519, ssh-rsa, ecdsa-sha2-nistp256. Three preceding '# Host ... found: line5/6/7' lookup notices are skipped by the entry. The current ed25519 fingerprint equals the bound fingerprint. The first rejection is record2/stdout line4/source known_hosts line6 because fields[1] is ssh-rsa; len(fields)!=3 is false.

This is a current local public-record observation. The execution_02 trace is consistent with this condition, but that run did not retain ssh-keygen stdout, so this audit does not manufacture an earlier stdout baseline. No remote server key exchange was performed.

## Exact remaining unknowns

- No server handshake/authentication, nvidia-smi, preflight, scope or case result was observed in execution_02 or this audit.
- No actual transport invocation or transport stub was run in this audit. Later stages are static source descriptions, not successful runtime evidence.
- The earlier execution_02 host query's raw output was not saved; the current output is separately timestamped and hashed.
- The fixed wrapper cannot currently be invoked without hitting its existing-output rejection. No output path was changed, deleted or renamed.
- No source algorithm, host parser, known_hosts, approval, wrapper or candidate was modified, and no execution_03 was created.
