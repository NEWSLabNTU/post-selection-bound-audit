# Prediction ledger schema and invocation

The shared table is native_v1/windows.jsonl. Each row fixes window/scenario, physical SDC, raw20, baseline ordered roster (SDC then at most 31 neighbours), complete ordered outside list, pose, native payload identity and per-window action count. Both models and both seeds consume the same file.

Actions use occupied neighbour slots numbered 1..n. S0 is the original roster. D:i removes slot i and compacts without refill. R:i:j removes i, compacts, and appends outside[j] (zero-based j). O:i moves the original slot-i actor to the final occupied position. O:n is retained as the identity operation. Windows without outside candidates retain S0, deletion and order actions. Windows without neighbours retain S0. No raw80 eligibility filter is applied.

SQLite predictions stores model, seed, checkpoint_sha256, window_id, sdc_id, anchor, action, consumed_ids, outgoing, incoming, top_index, xy60 and scores. The primary key is (window_id, action); model/seed/checkpoint are fixed for each output database and repeated in its records. metadata contains source action-table and adapter hashes, coordinate units and mode convention.

- xy60: little-endian float64 bytes, shape (6,60,2), WOMD world xy in metres. Reshape then take [:,:30,:] for the registered comparison.
- scores: little-endian float64 bytes, shape (6,), copied from native outputs without renormalization or mode reordering. NDPNet returns its trained sigmoid scores; DenseTNT returns its six selected native scores.
- top_index: zero-based first argmax of the original six scores. Top-1 trajectory is xy60[top_index]; the 3-second path is xy60[top_index,:30].
- consumed_ids: JSON array of physical IDs in encoder order. On-disk (window_id,action) joins the compact table and reconstructs the same roster.

NDPNet loads the Lightning state_dict into build_model, constructs a history-only native graph and passes its explicit roster to target_graph(training=False). It converts center-local refined xy using the fixed raw20 SDC pose exactly once. DenseTNT loads model state into VectorNet, uses explicit-roster vector_input(with_train_labels=False), do_train=False, do_eval=True and model.eval(). Each forward contains one window/action. DenseTNT's native Waymo decoder already returns world coordinates.

Later run on 118, from /home/thsxw/ndpnet_densetnt_evalprep_20261203, using /home/thsxw/cl820/cl823/venv/bin/python. run_ledger_r3.sh accepts model, seed and device. CPU is its default. A later run owner must assign non-training GPU capacity before using cuda; these commands neither reserve a GPU nor change serial training queues.

```
bash run_ledger_r3.sh ndpnet 20261006 cpu
bash run_ledger_r3.sh ndpnet 20261007 cpu
bash run_ledger_r3.sh densetnt 20261006 cpu
bash run_ledger_r3.sh densetnt 20261007 cpu
```

The wrapper selects the seed-specific formal terminal checkpoint and writes a new ledger_MODEL_SEED directory under /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203. The terminal loader requires epoch32 plus matching NDPNet training seed, member count and optimizer progress, or DenseTNT epoch30 plus matching seed/order/member/batch/update identity. An existing rolling last.pt does not establish terminal readiness. Formal ledger production has not been executed in this preparation.

The four-action rehearsals used existing one-center rehearsal checkpoints and separate rehearsal outputs. They exercise the checkpoint loader and full model forward but are not evidence of formal terminal-weight predictions or scientific outcomes.

The all-window action count is 3,299,254 per model/seed. The actual schema's logical payload/identity estimate is 20,171,408,069 bytes (40 bytes/row allowance for scalar metadata; excludes SQLite structure). Each four-row rehearsal database occupies 49,152 bytes. Extrapolating this observed 12,288 bytes/row including small-database metadata gives a conservative storage planning value of 40,541,233,152 bytes per model/seed, rather than claiming a measured full-ledger size. Four ledgers would budget 162,164,932,608 bytes.

