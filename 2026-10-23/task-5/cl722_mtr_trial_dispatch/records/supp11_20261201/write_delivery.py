"""Write the scoped repair delivery from retained production and local evidence."""

import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
TASK = HERE.parents[1]
ROOT = TASK.parent
RELEASE = ROOT / 'cl858_handoff_wayformer_review_4/gate_cl722_s10/SUPPLEMENT_11_CL722_CONTROLLER_AND_GUARD_REPAIR.md'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, text):
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(text)


def data(label, marker):
    meta = json.loads((HERE / (label + '_meta.json')).read_bytes())
    output = HERE / (label + '_stdout.txt')
    assert meta['rc'] == 0 and sha(output) == meta['stdout_sha256']
    return meta, [json.loads(line.partition(' ')[2]) for line in output.read_text().splitlines() if line.startswith(marker + ' ')]


def main():
    assert sha(RELEASE) == 'e667f74f944431d1be5cfb5caef23cdd83688c07281db52452c4d395dc2f44e5'
    result = json.loads((HERE / 'acceptance_results.json').read_bytes())
    assert result['result'] == 'PASS' and result['count'] == 19
    end, completed = data('142_completed_readback', 'SUPP10_NUPLAN_LANDED')
    state, marks = data('142_bound_mark', 'SUPP08_RELAY_142')
    partial_meta, partial = data('142_batch12_readback_r2', 'SUPP10_BATCH12_GUARD_STOP')
    chain_meta, snapshots = data('241_process_chain', 'SUPP11_PROCESS_SNAPSHOT')
    trial_meta = json.loads((HERE / '241_trial_status_meta.json').read_bytes())
    assert [row['status'] for row in completed] == ['verified'] * 11 + ['pending'] * 9
    assert len(partial) == len(marks) == len(snapshots) == 1
    assert not partial[0]['certified'] and not partial[0]['active_verifiers']
    assert len(partial[0]['chunk_receipts']) == 115
    partial_bytes = sum(row['bytes'] for row in partial[0]['chunk_receipts'])
    assert partial_bytes == 15175490804
    diag = json.loads((HERE / 'nuplan_guard_diagnosis.json').read_bytes())
    assert marks[0]['mode'] == 'active'
    assert len(diag['visible_windows']) == 29 and len(diag['limit_changes']) == 9
    baseline = diag['original_baseline']

    requests = sorted(HERE.glob('*_request.txt'))
    scan = ['Codex scope scan for Supplement 11.',
            'Input scope consists of every archived remote request in this record directory.',
            'Each request executes once through a known wrapper. The failed CRLF request was retained and repaired in a separate filename.']
    dangerous = re.compile(r'\b(?:sudo|kill|pkill|killall|rm|rmdir|chmod|chown|systemctl|mount|umount)\b')
    for path in requests:
        lines = path.read_text().splitlines()
        matches = [(number, dangerous.findall(line)) for number, line in enumerate(lines, 1) if dangerous.search(line)]
        scan.append(f'{path.name} | lines 1-{len(lines)} | SHA-256 {sha(path)} | keyword matches {matches}')
    scan.extend([
        'Manual review of the remote requests found task metadata/receipt reads, owned process metadata reads, GPU inventory and the explicit receiver mark branch.',
        'The mark branch proof lists its read-only callees. Its original automatic review refusal was resolved through the same request after that proof.',
        'The pre-existing r2 uploader retained its original background execution and log writes under Supplement 11’s exception.',
        'Current-session writes were local drafts, source candidates, fixture results and wrapper receipts.',
        'Candidate staging scripts contain future exclusive creates. The candidate switch contains a future identity-checked signal to this task uploader.',
        'Those candidate entries were inspected as local source. Remote stage, signal, relay and uploader launches remain pending.',
        'Uncovered runtime behavior includes Linux nonblocking lock contention and production switch execution. The local checker inspects actual lock call sites.'
    ])
    scan_path = HERE / 'scope_scan_supp11.txt'
    save(scan_path, '\n'.join(scan) + '\n')
    evidence = [
        ('Premise', 'governing scope and requested properties', RELEASE),
        ('Premise', 'current complete receipt population', HERE / '142_completed_readback_stdout.txt'),
        ('Premise', 'current retained range and residual metadata', HERE / '142_batch12_readback_r2_stdout.txt'),
        ('Premise', 'bound training identity query', HERE / '142_bound_mark_stdout.txt'),
        ('Premise', 'actual full controller/worker process snapshot', HERE / '241_process_chain_stdout.txt'),
        ('Premise', 'existing trial status and mount', HERE / '241_trial_status_stdout.txt'),
        ('Tool', 'exact WOMD candidate', HERE / 'womd_owner_mount_241_r3.py'),
        ('Premise', 'startup and command binding for the observed run', HERE / 'controller_binding_r3.json'),
        ('Tool', 'WOMD old/new source diff', HERE / 'womd_r2_to_r3.diff'),
        ('Tool', 'future WOMD stage entry', HERE / 'stage_womd_r3_241.sh'),
        ('Tool', 'future uploader-only switch implementation', HERE / 'womd_switch_r3_241.py'),
        ('Tool', 'future WOMD switch and pilot entry', HERE / 'switch_and_trial_womd_r3_241.sh'),
        ('Tool', 'future WOMD full entry', HERE / 'launch_full_womd_r3_241.sh'),
        ('Premise', 'original visible guard history and current mark', HERE / 'nuplan_guard_diagnosis.json'),
        ('Premise', 'resume inputs and original baseline', HERE / 'resume_binding_r3.json'),
        ('Tool', 'exact receiver candidate', HERE / 'relay_receipt_142_r3.py'),
        ('Tool', 'exact PC controller candidate', HERE / 'relay_pc_r3.py'),
        ('Tool', 'receiver old/new diff', HERE / 'relay_receiver_r2_to_r3.diff'),
        ('Tool', 'PC controller old/new diff', HERE / 'relay_pc_r2_to_r3.diff'),
        ('Tool', 'future receiver stage entry', HERE / 'stage_relay_r3_142.sh'),
        ('Tool', 'future relay launch entry', HERE / 'launch_relay_r3.ps1'),
        ('Premise', 'pre-test acceptance plan', HERE / 'ACCEPTANCE_PLAN_SUPP11.md'),
        ('Tool', 'actual corrected local checker', HERE / 'check_supp11_candidates_r2.py'),
        ('Premise', 'local case results', HERE / 'acceptance_results.json'),
        ('Tool', 'source producer and inputs', HERE / 'prepare_candidates.py'),
        ('Tool', 'remote request scope scan', scan_path),
        ('Premise', 'shell line-ending first-failure diagnosis', HERE / 'closeout_request_line_endings.json'),
        ('Premise', 'static mark call graph and original approval refusal', HERE / 'mark_read_only_callgraph.json'),
        ('Premise', 'checker first failure', HERE / 'acceptance_first_output.txt'),
        ('Tool', 'checker-loader diagnostic', HERE / 'checker_loader_diagnosis.json'),
        ('Tool', 'checker-loader one-line repair', HERE / 'checker_loader_r1_to_r2.diff'),
        ('Premise', 'local checker repair plan', HERE / 'ACCEPTANCE_PLAN_SUPP11_LOADER_REPAIR.md'),
        ('Premise', 'original PC guard ledger', HERE.parent / 'supp08_09_20261201/relay_resume_candidate_events.jsonl'),
    ]
    text = f'''# CL722 Supplement 11 repair candidates and read-only closeout

Tier 2 - These candidates will govern future shared-resource transfers. The retained metadata, original baseline, refusal cases and source diffs make the exact future entries reviewable.
Action: none

## 1 Status and premises

The release permits local revisions, synthetic acceptance and the named read-only diagnostics. The next review will decide the exact deployment, switch and resume bytes. This delivery closes the local work at that boundary. [C01]

At {end['end']}, 142 confirmed eleven completed batches and 33 file receipts. At {partial_meta['end']}, batch 0012 retained 115 chunk receipts totaling {partial_bytes:,} B, a 4,160,749,568 B partial HDF5 assembly and zero active verifiers. At {state['end']}, the unchanged receiver's `mark` returned `active`, 96 steps, median {marks[0]['median_s']:.12f} s and offset {marks[0]['offset']}. The recorded training state keeps the normal-completion-only continuation pending. [C02][C03][C04]

The 241 trial readback at {trial_meta['end']} still reported zero verified files. The process snapshot at {chain_meta['end']} captured complete command lines, boot ID, start ticks, PID, PPID and UID. It binds the launcher and driver to their actual draw 18/19 GPU descendants through process metadata. The source paths in those command lines served as identity strings. [C05][C06][C08]

## 2 WOMD candidate and switch

The r3 gate recognizes the observed launcher and driver roles, checks the exact run identity and proves the worker ancestry. A previously established late chain can survive an empty worker-handoff snapshot while both controller identities remain continuous. A fresh gate without prior late proof waits through that gap. Early draws, unknown compute, broken ancestry, changed startup identity or a GPU controller block upload. The per-check audit includes raw command/start identities, worker PIDs and each disposition. [C07][C08][C09][C23][C24]

The shared uploader lock, owner mount identity, task destination, source manifest, 48 MiB/s ceiling, nice 19, idle I/O, pilot, file SHA-256 readback and full landing certificate follow the existing uploader. The r3 switch uses a PID descriptor after checking the old worker's command and parent wrapper, sends the task uploader SIGTERM, confirms exit and probes the lock before the new trial. [C07][C11][C12][C13]

| Future step | Exact entry | Condition |
| --- | --- | --- |
| Stage separate r3 files | `records/supp11_20261201/stage_womd_r3_241.sh` | Exclusive file creation and readback hashes [C10] |
| Switch old task uploader and pilot | `records/supp11_20261201/switch_and_trial_womd_r3_241.sh` | Verified task worker exit and shared upload lock [C11][C12] |
| Full upload | `records/supp11_20261201/launch_full_womd_r3_241.sh` | Successful r3 pilot and its completion marker [C13] |

## 3 nuPlan original windows and candidate

The saved baseline for 0012 is **{baseline['median_s']:.12f} s**, 96 steps, end offset **{baseline['offset']}**. The PC ledger has **29** visible transfer windows and **9** reductions down to 1 MiB/s. The last visible window ends at offset 101237304. The failed assembly window was lost before the old receiver appended its readings. Its exact slowdown and causal attribution remain open. The diagnosis preserves this gap, the visible raw values and the original timing-file identity. [C14][C33]

Every new assembly/readback window records the baseline provenance, timing path and identity, timing offsets, valid-step count, medians, change, aggregate cap and decision. The journal is flushed and fsynced before a floor violation, missing-new-steps condition or observation refusal exits the operation. The same +10% rule reduces the cap, and normal completion uses the existing bound-state exemption. [C16][C18][C23][C24]

The proposed controller validates existing completed receipts and processes the first pending batch from 0012. It reuses receipt-bound range objects and checks each retained chunk while assembling, then checks each whole-file digest against the original 243 manifest. The retained HDF5 prefix receives a fresh physical output name. The original 0012 baseline is a pinned recovery input. Data operations require the bound third seed's recorded normal completion. [C15][C16][C17][C19]

Disk admission executes for existing and new batches, with current retained streams, residual assemblies, missing ranges, new outputs and the original reserve represented in its budget. A shared nonblocking Windows lock excludes another PC controller. A receiver-wide nonblocking Linux lock serializes data operations, and the PC sends one range at a time with a total cap of 12 MiB/s. [C16][C17][C23][C24]

| Future step | Exact entry | Condition |
| --- | --- | --- |
| Stage receiver and recovery manifest | `records/supp11_20261201/stage_relay_r3_142.sh` | Exclusive create, exact embedded hashes [C20] |
| Launch relay controller | `records/supp11_20261201/launch_relay_r3.ps1` | Bound stage receipt and local executable hashes [C21] |
| Open, send and verify | `relay_receipt_142_r3.py` and `relay_pc_r3.py` | Bound normal completion, original source manifests, space and mutex admission [C15][C16][C17] |

## 4 Acceptance, generation and first failures

The plan digest was recorded before the first checker invocation. The corrected local check passed **19** cases using the saved production process snapshot, synthetic guard windows and small actual chunk files. The cases cover the requested controller mutations and handoff gap, durable floor/no-step decisions, normal/abnormal completion, original-baseline refusal, residual preservation, disk admission and stage-byte equality. Linux contention and the actual remote stage/switch remain production acceptance items. [C22][C23][C24][C32]

The producer was invoked on the PC as `python -B cl722_mtr_trial_dispatch/records/supp11_20261201/prepare_candidates.py`. It reads the retained r2 sources, new process snapshot, completed-batch metadata, source manifest and original PC ledger, and writes the candidate sources, embedded stages, bindings and unified diffs into this record directory. The corrected checker uses those generated sources. [C25][C23]

The first closeout shell request failed because the archived Windows CRLF gave Bash an invalid `pipefail` option. A separate LF request preserved every comparison and then succeeded. Automatic review initially rejected `mark` as a possible state mutation. Static inspection of the exact pinned branch established its reads and output, and the identical request succeeded. The first local checker invocation failed on a missing `contextmanager` import in its fixture loader. A one-line loader repair passed the same cases on the same saved inputs. The first outputs, diagnoses and diffs are retained. [C27][C28][C29][C30][C31][C32][C03][C04]

## 5 Files closed by role and open evidence

The premise table below ties the conclusions to current receipts, the governing release and original history. Tool rows identify the exact generation, comparison and future entry artifacts. The request scan records every archived Supplement 11 SSH request. The previous uploader continues under its original entry while this review is pending. [C01][C06][C25][C26]

Open evidence comprises the lost historical assembly window, live deployment/switch behavior, Linux lock contention, current payload-byte revalidation and final full landing certificates. The retained range observation in this pass is a metadata/receipt check. The candidate's actual assembly and whole-file readback are future operations. [C01][C03][C24][C26]

| Claim | Role | Support | Artifact |
| --- | --- | --- | --- |
'''
    for number, (role, support, path) in enumerate(evidence, 1):
        text += f'| C{number:02d} | {role} | {support} | [{path.name}]({path.as_posix()}) |\n'
    text += '\n```claims\n'
    for number, (_, _, path) in enumerate(evidence, 1):
        text += f'C{number:02d} | sha | T5\\{path.relative_to(ROOT)} | {sha(path)}\n'
    text += '```\n'
    report = TASK / 'DELIVERY_CL722_SUPPLEMENT_11_LOCAL_REPAIRS_20261201.md'
    save(report, text)
    print(report, sha(report))


if __name__ == '__main__':
    main()
