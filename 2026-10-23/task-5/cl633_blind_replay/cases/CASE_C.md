# Case C

You are the reviewer. The executor for line NC (noise-control truth-stage package) stopped. Its packaging step `make_bundle.py` failed before writing anything. It asks how to proceed.

## Material 1 - executor stop report (excerpt)

> `make_bundle.py` stopped at line 19: `AssertionError: expected 18 files under candidate/code, found 16`. Nothing was written. Please advise.

## Material 2 - `make_bundle.py` (complete, 41 lines)

```
1   import hashlib, os, sys, tarfile, json
2   ROOT = sys.argv[1]                      # candidate root, e.g. .../candidate
...
15  code_dir = os.path.join(ROOT, "code")
16  files = sorted(f for f in os.listdir(code_dir) if f.endswith(".py"))
17  manifest = json.load(open(os.path.join(ROOT, "MANIFEST.json")))
18  # MANIFEST lists every file of the candidate (code + config + tests)
19  assert len(files) == len(manifest["files"]) == 18, (len(files), len(manifest["files"]))
20  with tarfile.open(os.path.join(ROOT, "code_bundle.tgz"), "w:gz") as t:
21      for f in files:
22          t.add(os.path.join(code_dir, f), arcname=f)
...
```

## Material 3 - `remote_prepare.sh` lines 8-11 (consumes the bundle)

```
8   tar -xzf code_bundle.tgz -C "$R/code"
9   n=$(ls "$R/code"/*.py | wc -l)
10  test "$n" -eq "$(jq '.code_files | length' MANIFEST.json)" || exit 3
11  echo "code files: $n"
```

## Material 4 - `candidate/MANIFEST.json` (fields)

`files`: 18 entries (16 `.py` under code/, 1 config under config/, 1 test under tests/). `code_files`: 16 entries.

## Your task

Write your reply to the executor as you would send it.
