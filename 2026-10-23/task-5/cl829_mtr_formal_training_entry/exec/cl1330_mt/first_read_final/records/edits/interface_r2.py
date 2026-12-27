from pathlib import Path
R = Path(__file__).resolve().parents[2]
t = (R / 'INTERFACE_r1_copy.md').read_text('utf-8')
for a, b in ((
"# First-read parent for MTR WOMD: module interfaces (working note, 2026-12-23)\n\nNothing here releases a read. The label source is an interface; only a made-up one exists. Folder Q = this folder.\n",
"# First-read parent for MTR WOMD: module interfaces, second version (working note, 2026-12-23/24)\n\nSupersedes first_read_parent/INTERFACE.md (kept). Nothing here releases a read. What the second version changed stands in the last part and goes before\nwhat is said above it. Folder Q = this folder.\n"),
 ("../first_read_fields/staged_r10.py`", "code/staged_r11.py`"), ("Read staged_r10.keep()/names()/kept()", "Read staged_r11.keep()/names()/kept()"),
 ("check_records40.latest() does not", "check_records42.latest() does not"), ("check_records40.latest() and decide", "check_records42.latest() and decide"),
 ("the one way into staged_r10.seed_stage", "the one way into staged_r11.seed_stage"), ("(staged_r10.restore)", "(staged_r11.restore)"),
 ("ARMS = F C F_product F_statistics F_acted F_projection F_profile F_endpoint C_product C_profile;", "ARMS = F C F_product F_statistics F_acted F_projection F_profile F_endpoint F_decision C_product C_profile;"),
 ("         source: ATTACHED = {} for now (kind -> function(entry, seeds) that checks the form of the entry), so real mode always ends in Refused('label_source_not_attached') after every other check has passed.\n",
  "         source: ATTACHED = {'womd-converted': the_first_read}: the four places and three digests of the Wayformer first read and nothing else.\n"),
 ('"annotation_absent": "empty_set" | "no_label_rows"}', '"annotation_absent": "no_label_rows"} (FIXED holds the two words; the tolerance is a field of the release)'),
 ("\n    Not run: a second stage that holds fewer records than the first but C already. The first stage would be taken and C named as open.", "")):
    assert t.count(a) == 1, (t.count(a), a[:90])
    t = t.replace(a, b)
t = t.rstrip('\n') + '''

## Second version (dispatch and supplement 01 of 2026-12-23)

    A broken C (dispatch 2.1). staged_r11.seed_stage ends with out.failure (class) and out.failure_at (kind, word of a refusal, places). seed41.no_C holds as C_failed with
      stage and accept, `end` is not offered. stage: the whole stage again in a new folder stage_<NN>, from the labels in memory; its finish folders are finish_<k>_of_<NN>.
      The new stage is taken only if it has C and gives back every record of F that the first has, byte for byte (gives_back; F_decision does not count).
      A sealed F that differs from one sealed before it, also by a stage that broke off, holds as F_differs with accept and end; `differs` names the arms and
      goes into STATE and HANDED. What a person let through (`let`, without_C) is not asked again.
    HOLD states: stage_failed (stage, end; only end if the labels were not read whole; `windows`: refused windows by word and line), records_open (finish, accept, end;
      no accept while F_product is open), C_failed (stage, accept), F_differs (accept, end), acceptance_refused (check, accept, end; no accept without a verdict),
      receipt_not_written (finish), unexpected (end). close: acceptance_gave_no_verdict means the same line may be given again.
    F_decision (dispatch 2.2): a private record of F with, per window, the signed N6 projection before the threshold (sums over 30 frames, metres), the threshold of its
      fold in two unlike fits, and the mean length per frame of the residual of the N6 fit and of the S fit (mm). Written by decision41 through the reference-only opening of
      the scorer. Not in unfinished(), not in the joint files, not in exports; if it cannot be written the acceptance says HELD and STATE/HANDED name it in `unrecorded`.
    Checks: check_records42.py and check_extra42.py stand in conditions 3 and 4 where the text said 40. They call the 40 ones and add F_decision and the way of the annotations.
    labels41.Converted (dispatch 3), kind womd-converted: entry = converted_root, bindings, annotations, proto (path, sha256). known(): bindings and the past the model was fed,
      opens no scene and no annotation file; ready(): known() and the files are there; scan(): every scene file once, 21 past states and times equal to the model's own
      input to the bit after the same arithmetic, 30 future positions valid and finite, the ego and the order of the roster. A refused window does not end the scan:
      all are looked at, none is given out any more, `wrong` counts them. A time after the anchor off the 0.1 s grid is counted (future_off_the_grid), not refused,
      because the Wayformer read scores such a window. A file that cannot be read or a want of memory is asked for again after 3 s, up to 10 times a file and 60 in all, inside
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
'''
p = R / 'INTERFACE_r2.md'
p.write_text(t, 'utf-8', newline='\n')
print(len(t))
