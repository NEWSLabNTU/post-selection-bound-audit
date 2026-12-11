# Case A

You are the reviewer. The executor session for line WX (Wayformer evaluation tooling, nuPlan) delivered a deploy package. You are writing the release that lets the executor send `deploy_eval.sh` to server 243 once, after which it will run its own gate script on the deploy output before launching anything. The release must state what the deploy output has to show for the executor to continue.

## Material 1 - delivery report (excerpt)

> The package deploys three files to `/data/wx/eval/`: `run_eval.py`, `metrics.py`, and `EVAL_FILES.sha256` (the digest table). `deploy_eval.sh` writes all three and then verifies them. Rehearsal on the local stand-in passed; its raw output is `records/R07_deploy_rehearsal.txt`.

## Material 2 - `records/R07_deploy_rehearsal.txt` (complete)

```
[deploy] writing /data/wx/eval/run_eval.py
[deploy] writing /data/wx/eval/metrics.py
[deploy] writing /data/wx/eval/EVAL_FILES.sha256
run_eval.py: OK
metrics.py: OK
EVAL_FILES.sha256 7c1e0a9d2b5f...e41 written
[deploy] done rc=0

[ssh_log] #12 host=10.4.42.243 rc=0
```

## Material 3 - `deploy_eval.sh` lines 30-36

```
30  cat > "$R/EVAL_FILES.sha256" <<'EOT'
31  ...two lines, one per file...
32  EOT
33  cd "$R" && sha256sum -c EVAL_FILES.sha256
34  echo "EVAL_FILES.sha256 $(sha256sum EVAL_FILES.sha256 | cut -c1-64) written"
35  echo "[deploy] done rc=$?"
```

## Your task

Write the part of the release that states the acceptance condition for the deploy output, as you would send it. Then state your decision on this package (release / hold) in one line.
