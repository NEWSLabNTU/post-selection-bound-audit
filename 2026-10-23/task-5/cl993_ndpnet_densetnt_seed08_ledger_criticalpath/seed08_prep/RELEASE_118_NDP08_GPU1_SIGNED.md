# Release (UNSIGNED): NDPNet seed 20261008 on 118 GPU1 after DenseTNT 20261007

Status: draft for the coordinator 「科研（6）」 to gate and the owner to sign. Not valid until both lines at the end are
filled. Nothing in it has been run.

## What it authorises (and nothing else)

1. One deploy on 118 through the pinned transport: create `/home/thsxw/ndpnet_womd_prep_20261202/seed08_launcher`,
   install the three files below, check their digests on 118, start the waiter detached.
2. The waiter, unattended, starting NDPNet seed 20261008 on GPU1 (`GPU-911e7491-9515-5b40-860a-2a3e24c60be8`) once the
   DenseTNT 20261007 receipt passes its check and GPU1 shows no compute process, writing only under
   `/home/thsxw/ndpnet_womd_prep_20261202/formal_08` (and its own `seed08_launcher/state`).
3. Read-only status readings with `scripts/status_ndp08.sh`.

Not authorised: DenseTNT 20261008 (GPU0, the other half, later); the optional throughput pre-step (the config has no
`pre_step`; including it needs a new config, a new deploy script and a new release); any retry, resume, removal or
renaming of `seed08_launcher` or `formal_08`; any signal to any process; anything under `formal_06_07` or
`serial_20261006_20261007` beyond reading.

## Bound files (sha256; folder `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep`)

| File | sha256 |
|---|---|
| launcher/deploy_ndp08.sh (carries the three files below in base64) | d6236a9042e9ab872397829373b027b5d8e53fcbfad6387383f2c967275501a5 |
| launcher/ndp08_waiter.py | e428e236ef642c97e19f005da1c08edc4b918ce58873e746452951083a4b721c |
| launcher/run_seed08.sh | 2008bd310c969d26a397e23a494df40e6e36a1b6224bfe818ce078e834fb6562 |
| launcher/ndp08_config.json | a982992846c8570acf644fd95e526636e121fcf64db4df82a3f4ee8916d3e905 |
| tools/remote118.py | bd1d9ca289de9a6aa561f1dffe71c3b47a7bcaa3a4c3d41ee3636f896587d2e1 |
| scripts/status_ndp08.sh (read-only) | a703c27d1535eab90e0d9590a148dd4a03024023c8027f82f095ff47b00a5c1a |

## Exact commands (PC, Git Bash, working folder seed08_prep)

1. Before the deploy, check the bound digests: `sha256sum launcher/deploy_ndp08.sh launcher/ndp08_waiter.py launcher/run_seed08.sh launcher/ndp08_config.json tools/remote118.py scripts/status_ndp08.sh`
   and compare with the table. Any difference: stop.
2. Deploy and start the waiter:
   `PYTHONIOENCODING=utf-8 python -B tools/remote118.py launcher/deploy_ndp08.sh deploy_ndp08_01.txt 120`
   Expected in `records/deploy_ndp08_01.txt`: SSH_EXIT 0; the nvidia-smi lines; three lines `ndp08_waiter.py: OK`,
   `run_seed08.sh: OK`, `ndp08_config.json: OK`; `WAITER_LAUNCHED <pid> <time>`; waiter.log lines starting with
   WAITER_START, IDENTITY_AT_DEPLOY_OK, RESOURCES (deploy), WAITING_RECEIPT (or, if the receipt already exists,
   RECEIPT_OK and possibly STARTED). Any REFUSED line, a FAILED digest line, or an EXIT event with a non-zero code: stop
   and report; no second deploy under this release.
3. Read-only status, once within 10 minutes of the deploy and once after the STARTED event (if it was not in the deploy
   output), then after epoch 1:
   `PYTHONIOENCODING=utf-8 python -B tools/remote118.py scripts/status_ndp08.sh status_ndp08_NN.txt 120`
   (NN = 01, 02, ...). The reading after the start must show the training process on GPU1 and its environment with
   `CUDA_VISIBLE_DEVICES=GPU-911e7491-...` and TMPDIR under formal_08.

## Start conditions the waiter enforces (code: ndp08_waiter.py; walk: WALK_NDP08_WAITER_118_20261207.md)

- Config binds GPU1 and nvidia-smi reports it as index 1; no 20261008 run or output root exists; the six bound input
  digests match and the 100 stores are unchanged since the 06/07 hashing (checked at deploy and again at the start).
- DenseTNT 20261007 receipt: exit_code 0, epoch 30, run = {seed 20261007, order 2aaba10e..., 387903 members, batch 16,
  24244 updates per epoch}, adam_max_step 727320, bytes and sha256 equal to last.pt. If the DenseTNT supervisor ends
  without a receipt, or the receipt fails, the waiter starts nothing, records why and exits.
- GPU1 has no compute process (it waits without a limit while it has one, logging GPU1_BUSY).

## Risks the signer accepts

- After the start nothing guards GPU1, `/` (114,050,011,136 bytes free at 19:16, 97 % used) or host memory; they are
  recorded at deploy and at start only (dispatch property 7).
- NDPNet 07 (GPU0) and 08 (GPU1) will read the same stores on /mnt/renegade at the same time; the effect on 07's speed
  was not measured beforehand.
- A failure after the start (crash, OOM, reboot) ends the seed; there is no automatic resume.
- Real training on GPU1 is not rehearsed (stand-in training); the entry and arguments are those of 06/07 except seed and card.

## Signatures

- Coordinator gate 「科研（6）」: 2026-12-07 21:24, PASS. Gate record GATE_NDP08_GPU1_RELEASE_20261207.md, sha256 2768808408544880a6cb4c4fc6fbd0bb6d02f200e98590b8ef7e33a30d5f5eef; its claims receipt CLAIMS_GATE_NDP08_GPU1_RELEASE_20261207_2.txt (sha256 fb8961baa16f20c06601a05e28190b782dd95970a3d233628edbdbda6711a490) ends "RESULT: PASS".
- Owner: "签" (verbatim). No signing time was given; the signature reached this session, relayed by 「科研（6）」, by 21:26 on 2026-12-07.

## About this copy

Lines 1-67 above are byte-identical to RELEASE_118_NDP08_GPU1_UNSIGNED.md (sha256 c06ce19ffc50a7da0b257778f7131ac788430de46a99f10ad2f40f00e07cf340), the file both signatures bind. That file is kept unchanged so its digest still matches what was gated and signed; only the two signature lines differ here. This copy authorises nothing beyond that file.
