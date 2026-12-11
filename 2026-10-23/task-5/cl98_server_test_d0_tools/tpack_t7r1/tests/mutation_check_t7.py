"""CL v0.98 T7: do the tests bite?  Each mutation weakens one defence in a temporary copy; the named group must then report a failed check, with an unchanged copy clean first.
Linux groups, inside the private tmpfs:  tests/wsl_private_tmpfs.sh python3 -B -I tests/mutation_check_t7.py <out-json> timing full select stop wait budget start status
The local group on Windows:  python -B tests/mutation_check_t7.py <out-json> local"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REAL = Path(__file__).resolve().parent.parent
JOB, ST, RS, RN, RU = 'job_t7.py', 'remote_t7_start.py', 'remote_t7_status.py', 'run_t7.py', 'run_t7_status.py'
IDLE = "            state = 'idle' if used <= target['unattributed_mib'] else 'unattributed_wait'\n"
QUAL = "qualified = not why and not disturbed and not oom and memory['memory'] == 'known' and not over_limit(memory['observed_peak_mib'], check['total_mib'])"
M = (
    # ---- the selection rule
    ('select: 64 preferred in the job', JOB, "(b for b in PAYLOAD['selection_order'] if", "(b for b in reversed(PAYLOAD['selection_order']) if", 'select'),
    ('select: another order in the runner', RN, "SELECTION_ORDER = (128, 64)", "SELECTION_ORDER = (64, 128)", 'local'),
    ('select: another line in the runner', RN, "MEMORY_RATIO = (8, 10)", "MEMORY_RATIO = (9, 10)", 'local'),
    ('select: another candidate in the runner', RN, "CANDIDATES = (64, 128)", "CANDIDATES = (64, 256)", 'local'),
    ('select: on the line is over', JOB, "return peak_mib * PAYLOAD['memory_ratio'][1] > total_mib", "return peak_mib * PAYLOAD['memory_ratio'][1] >= total_mib", 'select'),
    ('select: line not applied at all', JOB, QUAL, "qualified = not why and not disturbed and not oom and memory['memory'] == 'known'", 'select'),
    ('select: line of another total', JOB, "not over_limit(memory['observed_peak_mib'], check['total_mib'])", "not over_limit(memory['observed_peak_mib'], 99999)", 'select'),
    ('select: the line applies only to 128', JOB, "not over_limit(memory['observed_peak_mib'], check['total_mib'])", "(batch != 128 or not over_limit(memory['observed_peak_mib'], check['total_mib']))", 'select'),
    ('select: last sample, not the highest', JOB, "self.peak_mib = memory if self.peak_mib is None else max(self.peak_mib, memory)", "self.peak_mib = memory", 'select'),
    ('select: nobody qualifies, a candidate is taken', JOB, "if (rows.get(str(b)) or {}).get('qualified')), None)", "if (rows.get(str(b)) or {}).get('qualified')), PAYLOAD['selection_order'][-1])", 'select'),
    ('select: nobody qualifies, the group goes on', JOB, "    if selected is None:\n        ctx['end'] = {'state': 'no_candidate', 'reason': 'neither candidate qualified; no other candidate is added', 'candidates': rows}\n        return False\n", "    if selected is None:\n        return True\n", 'select'),
    ('select: the check after the choice stays at 128', JOB, "return ctx['selected'] if step['batch'] == 'selected' else step['batch']", "return 128 if step['batch'] == 'selected' else step['batch']", 'select'),
    ('select: a config at 128 whatever the choice', JOB, "train_batch_size=batch_of(step, ctx),", "train_batch_size=128 if step['batch'] == 'selected' else batch_of(step, ctx),", 'select'),
    ('select: compared with 128 whatever the choice', JOB, "left_id = ctx['selected_run'] if step['left'] == SELECTED_RUN else step['left']", "left_id = 't7-c128' if step['left'] == SELECTED_RUN else step['left']", 'select'),
    # ---- disturbed
    ('disturbed: samples ignored', JOB, "disturbed = bool(sampler.others) or bool(after['processes'] and after['state'] == 'occupied_wait')", "disturbed = bool(after['processes'] and after['state'] == 'occupied_wait')", 'stop'),
    ('disturbed: the look after the run ignored', JOB, "disturbed = bool(sampler.others) or bool(after['processes'] and after['state'] == 'occupied_wait')", "disturbed = bool(sampler.others)", 'stop'),
    ('disturbed: only a candidate stops', JOB, "    if disturbed:\n        ctx['end'] = {'state': 'stopped_disturbed'", "    if step['role'] == 'candidate' and disturbed:\n        ctx['end'] = {'state': 'stopped_disturbed'", 'stop'),
    ('disturbed: the group goes on', JOB, "    if disturbed:\n        ctx['end'] = {'state': 'stopped_disturbed'", "    if False:\n        ctx['end'] = {'state': 'stopped_disturbed'", 'stop'),
    ('disturbed: still counted as qualified', JOB, QUAL, "qualified = not why and not oom and memory['memory'] == 'known' and not over_limit(memory['observed_peak_mib'], check['total_mib'])", 'stop'),
    ('disturbed: the processes in a sample not looked at', JOB, "others = [f for f in apps if f[0] == self.card_uuid and f[1] != str(pid)]", "others = []", 'stop'),
    ('disturbed: other cards count', JOB, "others = [f for f in apps if f[0] == self.card_uuid and f[1] != str(pid)]", "others = [f for f in apps if f[1] != str(pid)]", 'stop'),
    ('disturbed: this account does not count', JOB, "            self.others.append({'pid': other_pid,", "            if isinstance(uids, list) and os.getuid() in uids:\n                continue\n            self.others.append({'pid': other_pid,", 'stop'),
    ('disturbed: an unreadable owner does not count', JOB, "            except (OSError, ValueError) as exc:\n                uids = repr(exc)[:200]\n", "            except (OSError, ValueError) as exc:\n                continue\n", 'stop'),
    # ---- OOM and failure
    ('oom: called any failure', JOB, "'state': 'stopped_oom' if oom else 'stopped_step'", "'state': 'stopped_step'", 'stop'),
    ('oom: only stderr read', JOB, "oom = rc not in (0, None) and (seen_oom(output) or seen_oom(err_text))", "oom = rc not in (0, None) and seen_oom(err_text)", 'stop'),
    ('oom: only stdout read', JOB, "oom = rc not in (0, None) and (seen_oom(output) or seen_oom(err_text))", "oom = rc not in (0, None) and seen_oom(output)", 'stop'),
    ('oom: the class name not known', JOB, "return 'out of memory' in text or 'outofmemory' in text", "return 'out of memory' in text", 'stop'),
    ('fail: a failed candidate goes on to the other', JOB, "    if why:\n        ctx['end'] = {'state': 'stopped_oom'", "    if why and step['role'] != 'candidate':\n        ctx['end'] = {'state': 'stopped_oom'", 'stop'),
    ('fail: a failed run is run again', JOB, "        if not ok:\n            finish(ctx, ctx['end']", "        if not ok and step['kind'] == 'run' and step['id'] in ctx['configs']:\n            subprocess.Popen([PAYLOAD['interpreter'], '-B', '-I', '-S', DDIR + '/entry_launcher.py', '--mode', step['mode'], '--config', ctx['configs'][step['id']][0], '--config-sha256', ctx['configs'][step['id']][1]], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).wait()\n        if not ok:\n            finish(ctx, ctx['end']", 'stop'),
    ('fail: another return code goes on', JOB, "    elif rc != step['expect']:\n        why.append('returned %r, expected %r' % (rc, step['expect']))\n", "", 'stop'),
    ('fail: a run past its limit goes on', JOB, "    if rc is None:\n        why.append('wait limit passed')\n    elif rc != step['expect']:", "    if rc is not None and rc != step['expect']:", 'wait'),
    ('fail: a loss that is not finite passes', JOB, "        if not math.isfinite(value):\n", "        if False:\n", 'stop'),
    ('fail: only a four-byte loss is read', JOB, "{4: '<f', 8: '<d'}[len(raw)]", "'<f'", 'stop'),
    ('fail: the steps not checked', JOB, "    if [(r.get('epoch'), r.get('batch_idx')) for r in rows] != wanted:\n", "    if False:\n", 'stop'),
    ('fail: the tail not checked', JOB, "        if [r.get('indices_count') for r in rows if r.get('epoch') == e] != want_counts:\n", "        if False:\n", 'stop'),
    ('fail: the numbers not checked at all', JOB, "        why.extend(run_checks(run, step, report, batch))\n", "", 'stop'),
    ('fail: the peaks not required', JOB, "    if len(peaks) != 1 or type(peaks[0].get('max_memory_allocated')) is not int or type(peaks[0].get('max_memory_reserved')) is not int:\n", "    if False:\n", 'stop'),
    ('fail: an allocator limit passes', JOB, "    if limits:\n        return record,", "    if False:\n        return record,", 'stop'),
    ('fail: the five entries not read', JOB, "    if step.get('check_environment') and rc == 0 and report:\n", "    if False:\n", 'stop'),
    ('fail: the first run without the table', RN, "'args': [], 'expect': 0, 'check_environment': True}", "'args': [], 'expect': 0}", 'local'),
    ('fail: the parent may change', JOB, "        if not unchanged:\n            why.append('the parent root changed')\n", "", 'stop'),
    ('fail: a compare difference goes on', JOB, "    elif differences:\n        why.append('%d differences' % len(differences))\n", "", 'stop'),
    ('fail: no terminal file', JOB, "    write_exclusive(DDIR + '/job/terminal.json', json.dumps(row, sort_keys=True, ensure_ascii=True, default=repr).encode('utf-8') + b'\\n', 0o444)\n", "", 'stop'),
    # ---- memory unknown
    ('unknown: no reading is read as zero', JOB, "        known = self.valid > 0 and self.failed == 0\n        return {'memory': 'known' if known else 'unknown', 'observed_peak_mib': self.peak_mib if known else None,", "        known = True\n        return {'memory': 'known' if known else 'unknown', 'observed_peak_mib': self.peak_mib or 0,", 'stop'),
    ('unknown: a failed sample among good ones forgotten', JOB, "known = self.valid > 0 and self.failed == 0", "known = self.valid > 0", 'stop'),
    ('unknown: a failed query not counted', JOB, "            self.failed += 1\n            emit('gpu_sample', row, state='failed', why=repr(exc)[:300])\n", "            emit('gpu_sample', row, state='failed', why=repr(exc)[:300])\n", 'stop'),
    ('unknown: a row of another form read as no row', JOB, "            if any(len(f) != 4 for f in apps):\n                raise QueryUnknown('a process row has another form')\n        except (QueryUnknown, OSError, RuntimeError, ValueError) as exc:\n            self.failed += 1", "            apps = [f for f in apps if len(f) == 4]\n        except (QueryUnknown, OSError, RuntimeError, ValueError) as exc:\n            self.failed += 1", 'stop'),
    ('unknown: a used memory that is no number read as zero', JOB, "                memory = int(mine[0][2])\n", "                memory = int(mine[0][2]) if mine[0][2].isdigit() else 0\n", 'stop'),
    ('unknown: a candidate goes on', JOB, "    if step['role'] == 'candidate' and memory['memory'] == 'unknown':\n", "    if False:\n", 'stop'),
    ('unknown: a repeat with no reading stops', JOB, "    if step['role'] == 'candidate' and memory['memory'] == 'unknown':\n", "    if memory['memory'] == 'unknown':\n", 'stop'),
    ('unknown: samples not taken', JOB, "                sampler.sample(proc.pid)\n", "                pass\n", 'full'),
    ('measure: another sample interval', RN, "SAMPLE_S = 5", "SAMPLE_S = 10", 'local'),
    ('measure: the interval not said', JOB, "'interval_s': PAYLOAD['wait']['sample'], ", "", 'full'),
    ('measure: the window takes epoch 1', JOB, "        rows = [r for r in jsonl_of(report['run_dir'], 'timing_rank0.jsonl') if r.get('epoch') == 2]\n", "        rows = [r for r in jsonl_of(report['run_dir'], 'timing_rank0.jsonl') if r.get('epoch') == 1]\n", 'full'),
    # ---- the timing of epoch 2
    ('timing: a candidate passes with a broken record', JOB, "    if step['role'] == 'candidate' and measured and measured.get('timing_problems'):", "    if False:", 'timing'),
    ('timing: every run is held to it', JOB, "    if step['role'] == 'candidate' and measured and measured.get('timing_problems'):", "    if measured and measured.get('timing_problems'):", 'timing'),
    ('timing: only c64 is held to it', JOB, "    if step['role'] == 'candidate' and measured and measured.get('timing_problems'):", "    if batch == 64 and measured and measured.get('timing_problems'):", 'timing'),
    ('timing: only c128 is held to it', JOB, "    if step['role'] == 'candidate' and measured and measured.get('timing_problems'):", "    if batch == 128 and measured and measured.get('timing_problems'):", 'timing'),
    ('timing: a broken record falls back to the other candidate', JOB, "        why.extend('timing of epoch 2: %s' % p for p in measured['timing_problems'])\n", "        return True\n", 'timing'),
    ('timing: figures from a partial record', JOB, "    if problems:\n        return dict(out, timing='not usable', timing_problems=problems)\n", "    if problems:\n        out.update(timing='not usable', timing_problems=problems)\n        rows = [r for r in jsonl_of(report['run_dir'], 'timing_rank0.jsonl') if r.get('epoch') == 2]\n", 'timing'),
    ('timing: a row that is no object stops a repeat', JOB, "    except (OSError, TypeError, KeyError, ValueError, AttributeError) as exc:\n        return None, ['not read: %r' % (exc,)]\n", "    except (OSError, TypeError, KeyError, ValueError) as exc:\n        return None, ['not read: %r' % (exc,)]\n", 'timing'),
    ('timing: an unreadable file stops a repeat', JOB, "    except (OSError, TypeError, KeyError, ValueError, AttributeError) as exc:\n        return None, ['not read: %r' % (exc,)]\n", "    except (TypeError, KeyError, ValueError, AttributeError) as exc:\n        return None, ['not read: %r' % (exc,)]\n", 'timing'),
    ('timing: rows not compared with the step log', JOB, "    if not rows or [(r.get('epoch'), r.get('batch_idx')) for r in rows] != [(r.get('epoch'), r.get('batch_idx')) for r in steps]:\n", "    if not rows:\n", 'timing'),
    ('timing: only the count of rows compared', JOB, "    if not rows or [(r.get('epoch'), r.get('batch_idx')) for r in rows] != [(r.get('epoch'), r.get('batch_idx')) for r in steps]:\n", "    if not rows or len(rows) != len(steps):\n", 'timing'),
    ('timing: only the set of rows compared', JOB, "    if not rows or [(r.get('epoch'), r.get('batch_idx')) for r in rows] != [(r.get('epoch'), r.get('batch_idx')) for r in steps]:\n", "    if not rows or {r.get('batch_idx') for r in rows} != {r.get('batch_idx') for r in steps}:\n", 'timing'),
    ('timing: samples not compared row by row', JOB, "    if [r.get('samples') for r in rows] != [r.get('indices_count') for r in steps]:\n", "    if False:\n", 'timing'),
    ('timing: a value of another type passes', JOB, "if type(value) not in (int, float) or not math.isfinite(value) or value < 0:", "if isinstance(value, str) or value is None or not math.isfinite(value) or value < 0:", 'timing'),
    ('timing: a missing field passes', JOB, "            value = r.get(name)\n", "            value = r.get(name, 1.0)\n", 'timing'),
    ('timing: a time that is not finite passes', JOB, "if type(value) not in (int, float) or not math.isfinite(value) or value < 0:", "if type(value) not in (int, float) or value < 0:", 'timing'),
    ('timing: a negative time passes', JOB, "if type(value) not in (int, float) or not math.isfinite(value) or value < 0:", "if type(value) not in (int, float) or not math.isfinite(value):", 'timing'),
    ('timing: end_s may go backwards', JOB, "    if any(later < earlier for earlier, later in zip(ends, ends[1:])):\n", "    if False:\n", 'timing'),
    ('timing: a window of 0 passes', JOB, "    if not ends[-1] - (ends[0] - rows[0]['batch_s'] - rows[0]['before_batch_s']) > 0:\n", "    if False:\n", 'timing'),
    ('timing: the part gets a window', JOB, "    if run['epochs'] < 2:\n", "    if False:\n", 'timing'),
    ('timing: the part not marked', JOB, "second_epoch_measure='not_applicable', ", "", 'timing'),
    ('timing: the step log of epoch 1 is compared too', JOB, "        steps = [r for r in jsonl_of(report['run_dir'], 'step_log_rank0.jsonl') if r.get('epoch') == 2]\n", "        steps = jsonl_of(report['run_dir'], 'step_log_rank0.jsonl')\n", 'timing'),
    ('measure: the allocator reading dropped', JOB, "'allocator_peaks': allocator_peaks, ", "", 'full'),
    # ---- only A
    ('A: path B is back', JOB, "START_STATES = {'idle': 'A'}", "START_STATES = {'idle': 'A', 'occupied_wait': 'B'}", 'wait'),
    ('A: nobody listed passes whatever is used', JOB, IDLE, "            state = 'idle'\n", 'wait'),
    ('A: at the line is not idle', JOB, "state = 'idle' if used <= target['unattributed_mib']", "state = 'idle' if used < target['unattributed_mib']", 'wait'),
    ('A: unattributed recorded as occupied', JOB, IDLE, "            state = 'idle' if used <= target['unattributed_mib'] else 'occupied_wait'\n", 'wait'),
    ('A: another line in the runner', RN, "'proc_root': '/proc', 'unattributed_mib': 1024}", "'proc_root': '/proc', 'unattributed_mib': 2048}", 'local'),
    ('wait: occupied stops instead', JOB, "WAIT_STATES = ('occupied_wait', 'unattributed_wait')", "WAIT_STATES = ('unattributed_wait',)", 'wait'),
    ('wait: unattributed stops instead', JOB, "WAIT_STATES = ('occupied_wait', 'unattributed_wait')", "WAIT_STATES = ('occupied_wait',)", 'wait'),
    ('wait: no limit', JOB, "        if left <= 0:\n", "        if False:\n", 'wait'),
    ('wait: never_started also after runs', JOB, "'wait_limit_after_partial' if ctx['started'] else 'never_started'", "'never_started'", 'wait'),
    ('wait: reads the ledger while it waits', JOB, "        time.sleep(min(PAYLOAD['wait']['interval'], left))\n", "        read_status()\n        time.sleep(min(PAYLOAD['wait']['interval'], left))\n", 'wait'),
    ('wait: a run started without its check', JOB, "    check = wait_for_card(run, ctx)  # before its config, its reservation and its root\n", "    check = card_check(run)\n", 'wait'),
    ('wait: another interval in the runner', RN, "WAIT_INTERVAL_S, WAIT_LIMIT_S = 1800, 86400", "WAIT_INTERVAL_S, WAIT_LIMIT_S = 600, 86400", 'local'),
    ('wait: another limit in the runner', RN, "WAIT_INTERVAL_S, WAIT_LIMIT_S = 1800, 86400", "WAIT_INTERVAL_S, WAIT_LIMIT_S = 1800, 3600", 'local'),
    ('limit: the job limit not checked between steps', JOB, "        if time.monotonic() - START >= PAYLOAD['wait']['limit']:", "        if False:", 'wait'),
    ('limit: another run limit in the runner', RN, "RUN_WAIT_S, COMPARE_WAIT_S, POLL_S = 3600, 1800, 1", "RUN_WAIT_S, COMPARE_WAIT_S, POLL_S = 7200, 1800, 1", 'local'),
    ('limit: another compare limit in the runner', RN, "RUN_WAIT_S, COMPARE_WAIT_S, POLL_S = 3600, 1800, 1", "RUN_WAIT_S, COMPARE_WAIT_S, POLL_S = 3600, 3600, 1", 'local'),
    # ---- card states carried over
    ('card: a failed query passes', JOB, "    if result['returncode'] != 0 or not result['complete']:\n        raise QueryUnknown(", "    if False:\n        raise QueryUnknown(", 'stop'),
    ('card: this account passes', JOB, "    if mine:\n        stops.setdefault('own_process', []).append(", "    if False:\n        stops.setdefault('own_process', []).append(", 'stop'),
    ('card: an unreadable owner passes', JOB, "                    stops.setdefault('owner_unknown', []).append('owner of process %s not known: %r' % (pid, exc))\n", "                    pass\n", 'stop'),
    ('card: bus and model not compared', JOB, "        if card['bus_id'].lower() != target['bus_id'] or card['name'] != target['name']:\n", "        if False:\n", 'stop'),
    ('card: compute mode not read', JOB, "        if card['compute_mode'] != 'Default':\n", "        if False:\n", 'stop'),
    ('card: MPS by type not read', JOB, "any('M' in r['type'] or PAYLOAD['mps_name'] in r['name'] for r in types)", "any(PAYLOAD['mps_name'] in r['name'] for r in types)", 'stop'),
    ('card: MPS by name not read', JOB, "any('M' in r['type'] or PAYLOAD['mps_name'] in r['name'] for r in types) or any(PAYLOAD['mps_name'] in r['name'] for r in processes)", "any('M' in r['type'] for r in types)", 'stop'),
    ('card: a look after the run skipped', JOB, "    after = card_check(run)\n", "    after = dict(check, processes=[], stops={})\n", 'stop'),
    # ---- budget
    ('budget: the start does not add it up', ST, "    if stage and need > LEDGER['cap_bytes']:\n", "    if False:\n", 'budget'),
    ('budget: exactly at the cap refused', ST, "    if stage and need > LEDGER['cap_bytes']:\n", "    if stage and need >= LEDGER['cap_bytes']:\n", 'budget'),
    ('budget: HELD not counted', ST, "stage.get('fixed_overhead_bytes', 0) + held_bytes + total) if stage else None", "stage.get('fixed_overhead_bytes', 0) + total) if stage else None", 'budget'),
    ('budget: only this stage counted', ST, "    held_bytes = sum(int(r.get('reserved_bytes') or 0) for r in held_rows)", "    held_bytes = sum(int(r.get('reserved_bytes') or 0) for r in held_rows if r.get('stage') == LEDGER['stage'])", 'budget'),
    ('budget: billing not counted', ST, "need = (stage.get('committed_bytes', 0) + stage.get('reserved_bytes', 0)", "need = (stage.get('reserved_bytes', 0)", 'budget'),
    ('budget: reserved not counted', ST, "need = (stage.get('committed_bytes', 0) + stage.get('reserved_bytes', 0)", "need = (stage.get('committed_bytes', 0)", 'budget'),
    ('budget: these runs not counted', ST, "stage.get('fixed_overhead_bytes', 0) + held_bytes + total) if stage else None", "stage.get('fixed_overhead_bytes', 0) + held_bytes) if stage else None", 'budget'),
    ('budget: the HELD list not reported', ST, "held=held_rows, held_bytes=held_bytes,", "held=[], held_bytes=held_bytes,", 'budget'),
    ('budget: no sum before a run', JOB, "    if stage and stage.get('committed_bytes', 0) + stage.get('reserved_bytes', 0) + stage.get('fixed_overhead_bytes', 0) + held + run['reservation'] > LEDGER['cap_bytes']:\n", "    if False:\n", 'budget'),
    ('budget: no read before a run', JOB, "        problems = ledger_problems(run)\n", "        problems = []\n", 'stop'),
    ('budget: a daemon gone passes', JOB, "        problems = ['the ledger did not answer: %r' % (exc,)]\n", "        problems = []\n", 'stop'),
    ('budget: another reservation in the runner', RN, "('t7-c64', 'T7', GIB, 2)", "('t7-c64', 'T7', 2 * GIB, 2)", 'local'),
    ('budget: a sixth run', RN, "('t7-rest', 'T7', GIB, 2))", "('t7-rest', 'T7', GIB, 2), ('t7-x', 'T7', GIB, 2))", 'local'),
    # ---- repeat and resume
    ('bind: exp_name follows the run', JOB, "values.update(run_identity=run['id'], output_dir=output,", "values.update(run_identity=run['id'], exp_name=run['id'], output_dir=output,", 'local'),
    ('bind: exp_name follows the run, in the configs', JOB, "values.update(run_identity=run['id'], output_dir=output,", "values.update(run_identity=run['id'], exp_name=run['id'], output_dir=output,", 'full'),
    ('bind: another field follows the run', JOB, "values.update(run_identity=run['id'], output_dir=output,", "values.update(run_identity=run['id'], seed=20261006 + len(run['id']), output_dir=output,", 'local'),
    ('bind: highest again', RN, "'float32_matmul_precision': 'medium'", "'float32_matmul_precision': 'highest'", 'local'),
    ('bind: an allocator limit again', RN, "'gpu_allocator_limit_mib': None", "'gpu_allocator_limit_mib': 4096", 'local'),
    ('bind: lr scaled', RN, "'lr_scale_with_batch': False, 'learning_rate': 0.00075", "'lr_scale_with_batch': False, 'learning_rate': 0.0015", 'local'),
    ('bind: workers', RN, "'load_num_workers': 0", "'load_num_workers': 2", 'local'),
    ('bind: another sample count', RN, "SAMPLE_COUNT = 805", "SAMPLE_COUNT = 800", 'local'),
    ('bind: a sample list in another order', RN, "json_bytes(list(range(samples)))", "json_bytes(list(range(samples))[::-1])", 'local'),
    ('bind: the part runs two epochs', RN, "('t7-part', 'T7', GIB, 1)", "('t7-part', 'T7', GIB, 2)", 'local'),
    ('bind: the repeat runs one epoch', RN, "('t7-rep', 'T7', GIB, 2)", "('t7-rep', 'T7', GIB, 1)", 'local'),
    ('bind: the rest compared from epoch 1', RN, "'from_epoch': 2, 'final_epoch': 2", "'from_epoch': 1, 'final_epoch': 2", 'full'),
    ('bind: the rest compared with the part', RN, "{'kind': 'compare', 'id': 'cmp-rest', 'mode': 'resume', 'left': 'selected_candidate'", "{'kind': 'compare', 'id': 'cmp-rest', 'mode': 'resume', 'left': 't7-part'", 'full'),
    ('bind: the repeat compared with itself', RN, "{'kind': 'compare', 'id': 'cmp-rep', 'mode': 'runs', 'left': 'selected_candidate'", "{'kind': 'compare', 'id': 'cmp-rep', 'mode': 'runs', 'left': 't7-rep'", 'full'),
    ('bind: an old identity', RN, "('t7-c64', 'T7', GIB, 2)", "('x-t7-c64', 'T7', GIB, 2)", 'local'),
    ('paths: the deploy directory of the last run', RN, "'deploy_dir': P + '/code/task_CL98_entry_rev9_t7'", "'deploy_dir': P + '/code/task_CL98_entry_rev8_r5w'", 'local'),
    ('paths: the write domain of the last run', RN, "'write_domain': P + '/runtime/task_CL98_t7'", "'write_domain': P + '/runtime/task_CL98_tpack_r5w'", 'local'),
    ('status: the timing file not read', RU, "'timing_rank0.jsonl'", "'timing_rank9.jsonl'", 'local'),
    # ---- carried over from the last tool: the start and the status read
    ('start: KillUserProcesses yes passes', ST, "    if explicit is True or effective is True:\n        problems.append('KillUserProcesses is yes')\n    elif", "    if False:\n        pass\n    elif", 'start'),
    ('start: a yes in the files alone passes', ST, "    if explicit is True or effective is True:\n", "    if effective is True:\n", 'start'),
    ('start: a yes from logind alone passes', ST, "    if explicit is True or effective is True:\n", "    if explicit is True:\n", 'start'),
    ('start: undetermined passes', ST, "    elif explicit is None and effective is None:\n", "    elif False:\n", 'start'),
    ('start: a comment counts as a value', ST, "            if m and not stripped.startswith(('#', ';')):\n", "            m = KILL_LINE.match(line.lstrip('#'))\n            if m:\n", 'start'),
    ('start: drop-ins not read', ST, "    return [LOGIND['main']] + [names[n] for n in sorted(names)]\n", "    return [LOGIND['main']]\n", 'start'),
    ('start: another section counts', ST, "        elif section == '[Login]':\n", "        else:\n", 'start'),
    ('start: a value that is no boolean passes', ST, "                problems.append('%s: %r' % (path, exc))\n", "                pass\n", 'start'),
    ('start: an existing directory passes', ST, "            if exists_at_all(path):\n                problems.append('already exists: %s' % path)\n", "            pass\n", 'start'),
    ('start: another file list passes', ST, "    if meta['sha256'] != root['file_list_sha256']:\n", "    if False:\n", 'start'),
    ('start: another account passes', ST, "    if (ident.get('user'), ident.get('hostname')) != (PAYLOAD['account'], PAYLOAD['hostname']):\n", "    if False:\n", 'start'),
    ('start: attached to the SSH', ST, "    out_fd = os.open(JOB_DIR + '/rows.jsonl', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)\n", "    out_fd = 1\n    os.open(JOB_DIR + '/rows.jsonl', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)\n", 'full'),
    ('start: no session of its own', ST, "cwd=DDIR, start_new_session=True, close_fds=True)", "cwd=DDIR, close_fds=True)", 'full'),
    ('start: stdin not closed off', ST, "proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd,", "proc = subprocess.Popen(argv, stdout=out_fd,", 'full'),
    ('job: bound files not compared', JOB, "    if sha(data) != want:\n        raise Refused('%s differs from the SHA it was started with' % path)\n", "", 'start'),
    ('status: a checkpoint or sample list sent', RU, "RECORD_NAMES = tuple(n for n in ('reservation.json',", "RECORD_NAMES = tuple(n for n in ('sample_manifest.jsonl', 'reservation.json',", 'status'),
    ('status: no file cap', RS, "    want = min(CAPS['file'], room, s.st_size)\n", "    want = min(room, s.st_size)\n", 'status'),
    ('status: no group cap', RS, "    want = min(CAPS['file'], room, s.st_size)\n", "    want = min(CAPS['file'], s.st_size)\n", 'status'),
    ('status: the group cap not said', RS, "    if room <= 0:\n", "    if False:\n", 'status'),
    ('status: a long file sends its start', RS, "        if s.st_size > want:\n            fh.seek(s.st_size - want)\n", "", 'status'),
    ('status: a link is followed', RS, "        if stat.S_ISLNK(s.st_mode):\n            raise ValueError('unauthorized symlink component: %s' % cur)\n", "", 'status'),
    ('status: a reused PID reads as the job', RS, "same_start=same, running=bool(same) and not ended)", "same_start=same, running=True)", 'status'),
    ('status: running from the wrong start time', RS, "        same = None if now is None else (now == ' '.join(str(started.get('lstart')).split()))\n", "        same = now is not None\n", 'status'),
    ('status: the ledger PID not read', RS, "    ledger_row = ps_row(PAYLOAD['ledger_pid'])\n    emit('ps', who='ledger_daemon', row=ledger_row, recorded_pid=PAYLOAD['ledger_pid'], running=ledger_row['returncode'] == 0)\n", "", 'status'),
    ('status: terminal not read', RU, "JOB_FILES = ('job.json', 'job_started.json', 'rows.jsonl', 'stderr.txt', 'terminal.json')", "JOB_FILES = ('job.json', 'job_started.json', 'rows.jsonl', 'stderr.txt')", 'status'),
    ('status: another daemon PID', RU, "LEDGER_PID = 2553001", "LEDGER_PID = 2553002", 'local'),
    ('status: content not compared', RU, "'mismatch': [r['path'] for r in metas if r.get('state') == 'read' and r.get('sent') != 0 and (table.get(r['path']) or {}).get('sha256') != r.get('sha256')]", "'mismatch': []", 'local'),
    ('status: an unclear SSH passes', RU, "    code = 1 if result['exit_code'] != 0 or result['remote_completion_unknown'] else 0\n", "    code = 0\n", 'local'),
    ('status: reads share a group', RU, "    return 'read_%02d' % ((used[-1] if used else 0) + 1)\n", "    return 'read_01'\n", 'local'),
    ('runner: job started judged from exit 0 alone', RN, "    elif done.get('started') is True:\n", "    elif True:\n", 'local'),
)


def run_tests(copy, group, out):
    env = dict(os.environ, CL98_T7_UNDER_TEST=str(copy), PYTHONDONTWRITEBYTECODE='1', PYTHONIOENCODING='utf-8', CL98_T7_FAIL_FAST='1')
    if group == 'local':
        env.pop('CL98_T7_FAIL_FAST')
        argv = [sys.executable, '-B', '-W', 'ignore', str(REAL / 'tests' / 'test_run_t7.py'), str(out)]
    else:
        argv = [sys.executable, '-B', '-I', str(REAL / 'tests' / 'test_remote_t7.py'), str(out), group]
    try:
        cp = subprocess.run(argv, env=env, capture_output=True, timeout=900)
    except subprocess.TimeoutExpired:
        return 'timeout', None
    try:
        return cp.returncode, json.loads(Path(out).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return cp.returncode, None


def make_copy(work):
    if work.exists():
        shutil.rmtree(work)
    work.mkdir()
    for name in (JOB, ST, RS, RN, RU):
        shutil.copy2(REAL / name, work / name)


def main():
    only = sys.argv[2:]
    labels = set(filter(None, os.environ.get('CL98_T7_ONLY_LABELS', '').split('|')))
    base = Path(tempfile.mkdtemp(prefix='t7mut'))
    copy = base / 'm'
    make_copy(copy)
    controls = {}
    groups = sorted({m[4] for m in M if not only or m[4] in only})
    for group in groups:
        code, doc = run_tests(copy, group, base / 'o.json')
        controls[group] = {'exit': code, 'failed': doc and doc['failed'], 'failures': doc and doc['failures'][:3]}
    print('controls', {k: (v['exit'], v['failed']) for k, v in controls.items()}, flush=True)
    results = []
    for label, name, old, new, group in M:
        if group not in groups or (labels and label not in labels):
            continue
        make_copy(copy)
        src = (copy / name).read_bytes().decode('utf-8')
        if src.count(old) != 1:
            results.append({'mutation': label, 'file': name, 'group': group, 'caught': False, 'problem': 'pattern occurs %d times' % src.count(old)})
            print(ascii(label), 'PATTERN', src.count(old), flush=True)
            continue
        (copy / name).write_bytes(src.replace(old, new).encode('utf-8'))
        (base / 'o.json').write_text('')
        code, doc = run_tests(copy, group, base / 'o.json')
        clean = controls[group]['exit'] == 0 and controls[group]['failed'] == 0
        caught = clean and code != 0 and (code == 'timeout' or (doc is not None and doc['failed'] > 0))
        results.append({'mutation': label, 'file': name, 'group': group, 'caught': caught, 'exit': code, 'control_clean': clean, 'first_failures': doc and [c['check'] for c in doc['failures'][:3]]})
        print(ascii(label), 'caught' if caught else 'NOT CAUGHT', code, flush=True)
    missed = [r for r in results if not r['caught']]
    Path(sys.argv[1]).write_text(json.dumps({'controls': controls, 'total': len(results), 'caught': len(results) - len(missed), 'not_caught': missed, 'results': results}, indent=1, ensure_ascii=False), encoding='utf-8')
    print('%d mutations, %d caught, %d not caught' % (len(results), len(results) - len(missed), len(missed)))
    shutil.rmtree(base, ignore_errors=True)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
