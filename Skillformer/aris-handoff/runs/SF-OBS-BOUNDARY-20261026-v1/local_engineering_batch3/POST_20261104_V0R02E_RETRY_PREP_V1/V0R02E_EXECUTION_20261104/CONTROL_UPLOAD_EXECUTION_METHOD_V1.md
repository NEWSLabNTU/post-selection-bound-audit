# V0R02E control-upload execution method V1

The exact runner argv approved for the one control-upload attempt is:

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe
-I
-B
D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v7.py
v0r02e
control-upload
```

- runner SHA-256: `d505de405fc16f45222d9913ce4f8169848ac03a0713a303c5cacb45db9e7c58`
- request SHA-256: `98fa827fe1c97e54f1b67617005ef1079b23a7896882413b2c94dd977686f954`
- review response SHA-256: `a59aaace7c2300ce34da7acd08ff3120b04d9942fb7ca0b8c58ea25974655f14`
- retry sidecar SHA-256: `258518f9693596a131f594535da8791851528261c8f2a3668e6241b7628ecc95`
- occupancy window: `v0r02e-hold`
- host network permission: requested only for this exact runner command
- retry permitted: no
- cleanup permitted: no
- automatic reconnect permitted: no

After the runner returns or host permission is denied, the gate must be closed before reading runner evidence.
