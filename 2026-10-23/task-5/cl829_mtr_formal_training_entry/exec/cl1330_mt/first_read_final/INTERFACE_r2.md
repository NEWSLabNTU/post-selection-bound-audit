# First-read parent for MTR WOMD: module interfaces, second version (working note, 2026-12-23/24)

Supersedes first_read_parent/INTERFACE.md (kept). Nothing here releases a read. What the second version changed stands in the last part and goes before
what is said above it. Folder Q = this folder.
`code/` is the package that would be deployed (flat, plus sub-packages copied unchanged). `rehearsal/` is test-only.

Rules for every module: Python 3.10 to 3.12; numpy only; terse, same style as `code/staged_r11.py`; no comments that narrate;
no new dependency; must run on Windows (PC rehearsal) and Linux (241). Where Linux has something Windows lacks (uid, 0600/0700, O_NOFOLLOW,
directory fsync) do it on Linux and skip it on Windows through one flag `POSIX = os.name == 'posix'`.
Errors: raise `Refused(category)` from `store41.py` for every refusal; category is a short fixed word with no value, no scene name.
JSON on disk: `wire(x)` = sorted keys, compact separators, allow_nan=False, one trailing newline, utf-8.

## store41.py  (writer A)

    class Refused(ValueError)
    def need(ok, category)            raise Refused(category) unless ok
    def wire(x) -> bytes;  def sha(b) -> hex;  def digest(h) -> bool   64 lower-case hex, not one repeated character
    def private(path)                 absolute, resolved = itself, a directory, own uid not 0, mode 0700 (POSIX)
    def fresh(parent, name) -> Path   private(parent); mkdir 0700 exist_ok=False; private(new); sync(parent)
    def sync(folder)                  fsync the directory (POSIX)
    def put(path, data) -> sha        O_WRONLY|O_CREAT|O_EXCL|O_NOFOLLOW (|O_BINARY on Windows), 0600, all bytes, flush, fsync file;
                                      then sync(parent)
    def checked(path, pin) -> bytes   regular file, own uid, one link, 0600 (POSIX), digest equal; returns the bytes
    def read_json(path, pin=None)     exact canonical JSON: wire(parsed) == bytes, else Refused

    ARMS = F C F_product F_statistics F_acted F_projection F_profile F_endpoint F_decision C_product C_profile; every one but F and C also as <arm>_<k>, k >= 2
    (no leading zero). F and C themselves have no suffix. Nothing else is accepted.
    MEMBERS = the eight names in ../first_read_fields/mtr_sink40.py NAMES

    class Sink(folder, log)           folder: a fresh private folder made by the caller with fresh(); log: callable(dict) for the
                                      administrative record (the parent passes one that appends a fsynced line outside the record folder)
      .begin_exclusive(seed, arm) -> handle   refuses a name not allowed, a name begun before in this folder, another seed than
                                      the first one used with this sink
      handle.write(b) -> number of bytes written     bytes only; must write all or raise
      handle.seal_and_verify(token) -> token          flush, fsync, close, re-open and re-read the file in blocks, digest equal to
                                      token and size equal to what was written, sync(folder); log(dict(event='sealed', arm, sha256, bytes)); return token
      .failed(seed, arm, kind)        never raises for a name that was never begun ('fit', or an arm whose begin_exclusive raised);
                                      closes the open handle if there is one, keeps the partial bytes, log(dict(event='failed', arm, kind)).
                                      Partial file: rename to `<arm>.partial` in the same folder? NO - leave it under a name that
                                      check_records42.latest() does not take for a record. Read staged_r11.keep()/names()/kept() and
                                      check_records42.latest() and decide: a partial `F_product` must not be taken as a sealed record when `F_product_2`
                                      exists (latest() takes the highest number, so this is fine) but a partial highest number would be. State the choice.
    class Aggregate(folder)           both `origin` and `store` of mtr_sink40.finish():
      .verified_private_aggregate_root() -> Path;  .bind_aggregate_member(name, pin) -> True (each of the eight names once, file digest equal)
      .put(path, data) -> pin;  .sync(folder);  .checked(path, pin);  .bound -> list of (name, pin)

## ledger41.py  (writer B)  reads INPUT/SELECTION/stage list/history files and the F, C, O, O_CERT ledgers

    class Files:  get(path, pin) -> bytes    pin is required and is a digest; no symlink, regular file, same stat before and after,
                                             length = st_size, digest equal. Counts .files and .bytes.
    class Source(files, inputs, ledgers, counts, cv_rule)
        inputs  = {"input": {path, sha256}, "selection": {path, sha256}, "stage": {path, sha256}, "npz_root": path}
        ledgers = {"20261006": {"checkpoint_sha256", "F": {root, pins, receipt}, "C": {...}, "O": {root, pins, closed}, "O_CERT": {...}}, ...}
                  pins: file name -> sha256, at least HEADER.json RUN_IDENTITY.json LEDGER.jsonl; READBACK.json when present (07 C has none)
        counts  = [windows, actions, order rows]
        cv_rule = "last_two_valid" (fit29.cl247_core.cv_pred) or "latest_consecutive_pair" (the rule of made35.gate_cv, re-implemented here)
      .roster()   reads the three lists, sets
          .ids (window_id in INPUT order), .origin (superset_index, strictly increasing), .lexical (rank of the id among ALL ids of the stage list
          sorted by utf-8 bytes, as wf_roster does), .cuts (items18_k31.history_tertile_cuts over the roster's stage rows, as the reviewed Wayformer
          adapter does), .index = sha(wire([ids, origin, lexical, [slots, outs] per window])), .fixed[i] (sid, ego, slots, outs, physical, stage row)
          Stage list: one canonical or plain JSON object per line, all 5,867 scenes in superset order, fields used: superset_index, scenario_id,
          sdc_id, N, context[], outside[] with track_id, rank, history_valid_frames, current_valid, current_distance, object_type. Join by scenario_id =
          window_id and check superset_index = SELECTION's. Re-index context/outside in slot/candidate order exactly as stage_objects() in
          <WF>/physical.py does.
      .histories()  once: reads every input npz with its digest (= item.sha256), keeps s0_obj_trajs (32,21,39) float32 and mask (32,21) bool in
          memory, checks history_valid_frames and current_valid of every object against s0 and candidate masks (as physical.stream does), and computes the
          constant velocity of every window under cv_rule. Sets .cv (list of (30,2) or None) and .cv_rules_differ (number of windows where
          the two rules give different answers, one of them None included)
      .open(seed)   checks headers of all four ledgers of that seed as cl1311 downstream.stream and order139s08/highest_order.source do: model equal between header and run
          identity, launch code, precision highest, s4b pass, epoch 40, packing, batch size, seed, checkpoint, input and selection digests, window
          order, row count, action totals = counts. Merged run identities (downstream.stream, 'merged_parts') as there. Returns nothing; cached.
      .meta(i, selected=None) -> SimpleNamespace(sid, ego, superset_index, lexical, slots, outs, physical, stage, objects, selected_ids, history)
      .formal(seed, order=True) -> generator of (m, raw, side, oside, oarr)     order=False: oside = oarr = None, O is not opened
      .certificate(seed, order=True) -> the same for C and O_CERT
          raw = the shard's arrays as downstream.read_shard returns them (float32), unchanged. Main shards through downstream.read_shard, order shards
          through a copy of highest_order.reference (that module imports GPU code, do not import it) with verify that file names are the canonical ones.
          One window in memory at a time. The same generator serves every opening (first pass, second view, finish()).
    def context(m) -> (ctx18, speed)  the separately written recomputation for the independent channel: copy independent_context() of <WF>/physical.py
          or inputs.py (whichever holds it), unchanged but for `need`
    def table(files, spec, seed) -> (cuts(9,), values(10,30,2))   spec = {"origins": {path, sha256}, "closed": {path}, "files": {path}, "fit": {path}} for the real one:
          the digest chain of receive08/feed29.table, copied; spec = {"fit": {path, sha256}, "kind": "made-up"} for made-up data: same shape checks, digest only.

## release41.py  (writer C)

    def check(path, expected, *, now_ns, code_root, host, uid, interpreter) -> SimpleNamespace(doc, sha, mode)
      1. expected must be a digest given from outside; the file's bytes must have it and be canonical JSON (read_json).
      2. exact key set of the document (a missing or an extra key refuses). No value anywhere may be null (except where stated), empty, a digest that is not digest(),
         or a text containing a placeholder mark (TO_BE_FILLED, TBD, <...>, 待填, 待签).
      3. every {path, sha256} pair: file exists, digest equal. ALL paths are checked for existence before any file is hashed. Label payloads are neither
         opened nor hashed nor stat-ed: only their entry is checked for form.
      4. mode "real": host newslab-server-241, uid 1000090, counts [5858,3150786,148468], POSIX, no `rehearsal` key, labels.kind must name an attached
         source: ATTACHED = {'womd-converted': the_first_read}: the four places and three digests of the Wayformer first read and nothing else.
         mode "made-up": every path of data, ledgers and root must lie under the document's `rehearsal.root`, and labels.kind == 'made-up'.
      5. valid_from_ns <= now < expires_ns, asked only until admin/ACCESS_20261006.jsonl exists under a root of this release; status ACTIVE_ONCE; attempt 1; seeds in order.
      6. code: exact set of files below code_root (no extra file but __pycache__-free) = the manifest, each digest equal.
      7. registration (real mode; in made-up mode a made-up page is checked the same way): {page:{path,sha256}, signature:{path,sha256}, signed_by}: the page's
         bytes must contain the digests of projection39.py and endpoint40.py as the manifest has them; the signature file must contain the page's digest.
         No digest of the page or of the signature is written in any program.
      8. science_lock {path,sha256} (the document that lifts it), owner_ruling {path,sha256}, access_log {path, instruction} form only.
      9. order_control: the paragraph of CL1177 line 31 (without the leading "> "), compared with the text itself kept in the module.
     10. conditions: the five numbered conditions, compared with the text kept in the module (delivery c29eb015, section three).
     11. disclosures: {"20261007": {"exception": "07B", "C_exit": 1, "C_original_readback": false}, "20261008": {"exception": "08B", "original_exit": 1, "original_failure_mark": true}} exactly.
     12. science: {"tolerance":[mm, feature] both finite >= 0, "cv_rule": one of the two, "annotation_absent": "no_label_rows"} (FIXED holds the two words; the tolerance is a field of the release)
    TEMPLATE(): the same document with every open field marked TO_BE_FILLED; check() must refuse it. The module can print it: `python release41.py template`.

    Document keys: kind="MTR_WOMD_FIRST_READ", version=1, mode, status, run, attempt, host, uid, interpreter{path,sha256,python,numpy}, valid_from_ns, expires_ns, root
    (absolute, its parent exists, may exist only if it carries this release's own digest file admin/RELEASE.json; its parent and the spare
    folder are private, 0700; <root>.USED beside it is written when the root is made, and a release whose root was made once cannot make it again), spare_root (absolute or the word "none"), seeds,
    counts, code_root, code{relative path: sha256}, registration, science_lock, owner_ruling, access_log, order_control, conditions, disclosures, science,
    inputs, ledgers, tables{seed: spec}, labels{kind, ...}, poll_seconds; and only in made-up mode rehearsal{root, files: "disk"|"generated", module{path,sha256}|"none", args{}}.

## labels41.py and the processes seed41.py, joint41.py, parent41.py  (written by the main session)

    labels: an object with  ready() -> refuses unless all it will open is there; opens nothing; asked for the three seeds in the label-free pass and once more
    right before the access record;  scan(rows) -> yields (sid, valid (30,) bool, y (30,2) float64) once, in roster order;  annotations(ids) -> {sid: {"selected": set of text ids,
    "unresolved": int}}, asked again only if it raised.
    rows = [dict(scenario_id, sdc_id, superset_index)]. The access record is written before scan() is called. Behind it, in the same file admin/ACCESS_<seed>.jsonl, one more line at once
    whenever a label file is asked for again and one each time the label files were taken: {at, seed, state: 'a label file is asked for again' | 'label files read' | 'label files not read to the end', read_again: n}.
    n counts every asking for a label file beyond its first, over the whole process: after a passing fault of the disk or the memory, and of the annotation file by a stage ordered again. A digest that is not
    the one in the bindings is refused at once; the stage is then ordered again by the owner alone (answer41.py). The last such line holds; if it cannot be written the read goes on.

## makeup41.py in rehearsal/  (writer D): made-up ledgers in the REAL file format

    def build(folder, *, seeds=SEEDS, kinds=(), gates='ppp') -> dict(inputs=..., ledgers=..., tables=..., labels=..., counts=...)   the entries the release needs
      From the windows of ../first_read_fields/made40.py / made38.py / made35.py (same seeds, same ids, same values as d.seed_inputs() gives, n = 25), written as:
        inputs/INPUT.json, SELECTION.json, w/<sha256(window_id)[:24]>.npz (14 members as recorded), stage.jsonl (a few extra scenes that are not in the roster, so that
        superset_index and lexical rank are not 0..n-1), ledgers/<seed>/{F,C,O,O_CERT}/{HEADER.json,RUN_IDENTITY.json,LEDGER.jsonl,READBACK.json,w/*.npz} (07 C without READBACK),
        with real dtypes (traj/probs/kept_traj float32, kept_ids int64, top1 int16, a_type int8, o_slot int16, i_index int32, side_json uint8, the w_ arrays),
        the 18 side_json keys, order shards with order_object_ids, tables/<seed>.json, labels/<seed-independent>.npz with y and valid bits and annotations.json.
        One window with fewer than 31 neighbours, one with 0 neighbours, three with no candidates, two with 33 candidates.
    Everything must pass cl1311 downstream.read_shard and order_view.project unchanged.
    A second class Generated(n, ...) with the same get(path, pin) as ledger41.Files that builds the bytes of any file of a FULL-SIZE made-up set in memory (5,858 windows,
    3,150,786 actions, 148,468 order rows; window shapes from run_big40.shape_of('real') adjusted so that the three totals are met exactly and one window has 7,441 actions),
    deterministic, never the whole set in memory; digests of shards computed once per process set and cached to a small index file in the rehearsal root.

## After the reviews (2026-12-23)

    common41.stage(src, doc, seed, table, draws, truth, sink, tolerance) is the one way into staged_r11.seed_stage: the label-free pass and the read both call it.
    prelabel41 runs it whole on a stand-in truth made from the forecasts (a tenth of the mm tolerance, a constant velocity 100 m away so that the usability gate passes and C
      is reached), writes to Nowhere, and keeps 'through' and no number.
    root/admin: ACCESS_<seed>.jsonl before the labels are opened; STATE_<seed>_<k>.json when the stage is over, after every finish() and
      before every acceptance, the last one counts; HANDED_<seed>.json when the seed is accepted;
      HOLD_<seed>_<k>.json and root/orders/ORDER_<seed>_<k>.json, words finish, stage, check, accept, end; ALIVE_<seed> locked while the process lives.
      ACCESS without HANDED and the process gone: the parent starts `seed41 ... close`, which accepts and hands over and has no label source, if there is a
      STATE or a sealed F_product; otherwise attempt_consumed. Where records were sealed after the last STATE, or there is none, close first writes the next
      STATE from the sealed files (made: 'from the sealed files; ...'; unlogged: files without their line in STORE_<seed>.jsonl; open: what is missing, C too;
      changed: records damaged or gone, their digest stays the one of the last STATE or of their line, for the journals F and C the one in the header of their product;
      passed_over: STATE files that are damaged or contradict a file and its line, the one before them is used; spare: 'absent' if the spare disk is not there
      while something is missing). Only F_product has to be whole: records_changed. spare_disk_absent where no F_product is seen without that disk.
      Before HANDED the hand-over is opened once as the joint step will (staged_r11.restore): joint_step_would_refuse.
      Where something is open, changed, unlogged or passed_over, or the acceptance refuses, it takes root/orders/ORDER_<seed>_close.json = {seed, hold: digest of the last STATE,
      action: accept, by}. While the process of the seed lives, the parent says seed_is_running and starts nothing.
      STATE, HANDED, PRELABEL and JOINT are written under <name>.new_<k> and renamed (common41.whole): a name that is there is whole.
    The parent holds LOCK; a second parent ends with another_parent_is_running.
    folder_absent, folder_rights, folder from the parent: the folder above root, or spare_root. A spare disk lost for good: an empty folder of the user, 0700, at
      spare_root, then the same line; what lay there is named and a person is asked.
    Known and left as it is, both only names of failed tries in handed.unrecorded after a death: a finish() that sealed nothing just before the death is not
      named, nor its folder; without a STATE the failed tries of an earlier stage are named beside those of the stage in use.

## Second version (dispatch and supplement 01 of 2026-12-23)

    A broken C (dispatch 2.1). staged_r11.seed_stage ends with out.failure (class) and out.failure_at (kind, word of a refusal, places). seed41.no_C holds as C_failed with
      stage and accept, `end` is not offered. stage: the whole stage again in a new folder stage_<NN>, from the labels in memory; its finish folders are finish_<k>_of_<NN>.
      The new stage is taken only if it has C and gives back every record of F that the first has, byte for byte (gives_back; F_decision does not count).
      A sealed F that differs from one sealed before it, also by a stage that broke off, holds as F_differs with accept and end; `differs` names the arms and
      goes into STATE and HANDED, `counts` in the HOLD says which F `accept` hands over: after a C stop the one sealed first, without C; after stage_failed the one given
      again, with C. After stage_failed the question comes behind finish(), so that F_product is sealed while it waits; if the two stages cannot be compared (three tries),
      that counts as different and the fault says F_not_compared. What a person let through (`let`, without_C) is not asked again, also not when C makes the stage be given again.
    HOLD states: stage_failed (stage, end; only end if the labels were not read whole; `windows`: refused windows by word and line), records_open (finish, accept, end;
      no accept while F_product is open), C_failed (stage, accept), F_differs (accept, end), acceptance_refused (check, accept, end; no accept without a verdict),
      receipt_not_written (finish), unexpected (end). close: acceptance_gave_no_verdict means the same line may be given again.
    F_decision (dispatch 2.2): a private record of F with, per window, the signed N6 projection before the threshold (sums over 30 frames, metres), the threshold of its
      fold in two unlike fits, and the mean length per frame of the residual of the N6 fit and of the S fit (mm). Written by decision42 through the reference-only opening of
      the scorer. Not in unfinished(), not in the joint files, not in exports; if it cannot be written the acceptance says HELD and STATE/HANDED name it in `unrecorded`.
    Checks: check_records42.py and check_extra42.py stand in conditions 3 and 4 where the text said 40. They replace the 40 ones and do not call them: every check of the 40 ones stands in them unchanged; check_records42 adds F_decision and SHAPES42, check_extra42 only names the new file. How a window without annotations is fed is checked in the read (fit29/main.py), not here.
    labels41.Converted (dispatch 3), kind womd-converted: entry = converted_root, bindings, annotations, proto (path, sha256). known(): bindings and the past the model was fed,
      opens no scene and no annotation file; ready(): known() and the files are there; scan(): every scene file once, 21 past states and times equal to the model's own
      input to the bit after the same arithmetic, 30 future positions valid and finite, the ego and the order of the roster. A refused window does not end the scan:
      all are looked at, none is given out any more, `wrong` counts them. A time after the anchor off the 0.1 s grid is counted (future_off_the_grid), not refused,
      because the Wayformer read scores such a window; the same for a time of the past (past_off_the_grid), which real inputs have. A file that cannot be read, or a want of memory
      anywhere in a window, is asked for again after 3 s, up to 10 times a window and 60 in all, inside
      the one access record (`read_again`); a wrong digest is not. Annotation ids are text; a number is refused.
      It needs google.protobuf and runs the message program by digest; it needs no metadrive (a dictionary class of its own name stands in while the pickle is read).
    No annotation (no_label_rows): selected_ids is None if and only if has_annotation is False, else main refuses; such a window gives no label rows.
    Label-free release: kind MTR_WOMD_LABEL_FREE_PASS, no registration, science_lock, owner_ruling, access_log; labels = {kind: none, closed: [places]}. Only check and prelabel
      run. labels41 is closed: a call for a label ends the process at once with exit 11, category Called; no input may lie below a closed place.
    PRELABEL_<seed>.json also has (measure41): apart_mm (thresholds, C, W1, W2, W4), apart_feature, apart_windows, below_a_hundredth, S0_F_to_C_mm (mean, median, max over the
      windows of the mean distance over 30 frames), unrecorded, cv_rules_differ, files, bytes, read_seconds, peak_mb, seconds. It is a gauge: fit29/independent.py is not touched.
    parent41: asks for 6 GB of free memory per label-free process still to run and 4 more before it starts them (real releases).
    FIRST_READ_PACE: a name of the environment that holds the path of a file with the MB/s one process may read; asked at every file. Without it nothing is slowed.
      The real read runs without it.
    watch/look41.py and watch/answer41.py: the look at admin/ and the answer to a HOLD; exit codes and refusals in their first lines.
