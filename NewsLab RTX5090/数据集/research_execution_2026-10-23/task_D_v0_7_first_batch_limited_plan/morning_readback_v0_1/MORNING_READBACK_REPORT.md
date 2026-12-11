# First-batch morning readback

## Decision

Scene conversion completed successfully, but the first batch is **not accepted** because the required real preprocessing and target-identity gate did not run. The controller failed closed before creating the AutoBot H5 output root, did not run Wayformer, and did not start batch 0002.

## Conversion result

- Expected: 8 recordings, 1,416 anchors, 15,772 eligible targets.
- Converted and committed: 1,416 scenarios from all 8 recordings.
- Production manifest identity count: 1,416.
- Complete cheap closure: exact scenario-file set, summary set, mapping set, manifest identity count, and bound-list hash all PASS.
- Scene ledger commit: 4,827,504,640 bytes; post-exit tree allocation: 4,827,496,448 bytes; cleanup difference: 8,192 bytes.
- Conversion stderr: empty.
- Conversion interval: 01:38:55.914671 to 01:52:04.686685 (+08:00), 788.772 seconds.
- Throughput: 1.795 converted scenarios/s.

The 15,772 number is the registered eligible-target total for the converted anchors. Conversion does not materialize model targets, so it is not reported as 15,772 targets processed.

## Gate result

The frozen sample contains one maximum-target anchor from each of the eight recordings: 8 anchors and 292 expected targets. This is a fixed sample, not an all-1,416-anchor target check.

AutoBot failed before preprocessing or H5 creation:

`EXTENSION_REQUIRED: request at least 65536 additional bytes before writing`

The gate supplied the full 1 GiB reservation as the next-write amount, while the ledger-backed writer also requires a 64 KiB safety margin. Consequently:

- AutoBot output root does not exist.
- AutoBot actual preprocessed targets: 0.
- Target triple comparison: NOT RUN.
- Ego-to-`metadata.sdc_id` comparison: NOT RUN.
- AutoBot reservation is HELD at 1,073,741,824 bytes with ledger actual written bytes 0.
- Wayformer was not run and received no reservation.
- `FINAL_GATE.json` was not produced.

This is an orchestration/ledger-authorization failure before data processing; it is not evidence that the sample identities passed or failed.

## Production and authorization state

- v1.2 scheduler PID 117890 remains the sole opener of SQLite, WAL, SHM, and scheduler socket.
- Current free bytes at readback: 8,402,804,256,768.
- In-flight unwritten bytes: 1,073,741,824, entirely the AutoBot HELD reservation above.
- No batch-0002 output or reservation was found.
- The first-batch controller has exited in `FAILED_NO_CONTINUATION`.
- No full H5 job or model training was started.

The readback was entirely read-only. The failed gate, absent H5 root, HELD record, converted scenes, logs, and index were preserved. No retry, close-held, rollback, signal, or later-batch dispatch was attempted.

## Evidence

- `results/batch_index.json`: SHA256 `062ad7d36c087175406615e4b3169a6de340beb159382199dff8dceeb3176843`
- `production_manifest.json`: SHA256 `3059b1435b1eb2efc9a7b9256dfba237accb2902c92f581545a66441e3aca919`
- `state.json`: SHA256 `5283cdd3ff20957530795c6487ee9867dadd55c160e0fca0760a641c68537ce2`
- `logs/autobot.stderr`: SHA256 `9765fab5922fb8b09d654ab08fa451b2ef003e450ba2df39ffd17250d0b638dd`
- `logs/convert.stderr`: empty-file SHA256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `sample.json`: SHA256 `82844a6c52cd994c16edaa3af07e03bc579ed40af1346dde97a16d14e907dbfb`
