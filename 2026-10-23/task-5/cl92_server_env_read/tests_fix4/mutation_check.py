"""Mutation check of the CL v0.92 fix4 fixtures: each mutation breaks one rule in a temporary copy of tool_fix4/, the stdin files and
the SHAs bound in the runner are rebuilt for that copy, and the suite must then fail.  Run in WSL as a non-root user.  Nothing here connects anywhere."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(os.path.dirname(HERE), 'tool_fix4')
R = 'remote_env_read.py'
N = 'run_env_read.py'
MUTATIONS = [
    ('root link check dropped', R, "    problem = verify_components(root)\n    if problem:\n        emit(dict(row, **problem))\n        return\n    entries = []", "    entries = []"),
    ('symlink component passes the walk', R, "if stat.S_ISLNK(info.st_mode):\n            return {'status': 'unchecked', 'refused': 'symlink_component'", "if False:\n            return {'status': 'unchecked', 'refused': 'symlink_component'"),
    ('purelib authorized by what the interpreter reports', R, "    if purelib != plan['purelib_expected']:\n        return {'status': 'unchecked', 'refused': 'purelib_differs_from_plan', 'observed': purelib}\n", ""),
    ('purelib components not walked', R, "    return verify_components(purelib)\n", "    return None\n"),
    ('realpath put back in check_file', R, "    fields = {'is_symlink': False}\n    if '..' in full.split('/'):", "    os.path.realpath(full)\n    fields = {'is_symlink': False}\n    if '..' in full.split('/'):"),
    ('full checked with lstat before the walk', R, "    fields = {'is_symlink': False}\n    if '..' in full.split('/'):", "    try:\n        os.lstat(full)\n    except OSError:\n        pass\n    fields = {'is_symlink': False}\n    if '..' in full.split('/'):"),
    ('full checked with islink before the walk', R, "    fields = {'is_symlink': False}\n    if '..' in full.split('/'):", "    os.path.islink(full)\n    fields = {'is_symlink': False}\n    if '..' in full.split('/'):"),
    ('intermediate components skipped', R, "    below = parts[len(base_parts):]\n    current = base\n", "    below = ['/'.join(parts[len(base_parts):])]\n    current = base\n"),
    ('walk does not stop at a link', R, "        if stat.S_ISLNK(info.st_mode):\n            fields.update(is_symlink=True, link_path=current)", "        if False:\n            fields.update(is_symlink=True, link_path=current)"),
    ('link followed by following lstat with stat', R, "            info = os.lstat(current)\n", "            info = os.stat(current)\n"),
    ('link target probed on refusal', R, "                fields['link_target'] = os.readlink(current)\n", "                fields['link_target'] = os.readlink(current)\n                fields['target_exists'] = os.path.exists(current)\n"),
    ('link target text not recorded', R, "                fields['link_target'] = os.readlink(current)\n", "                pass\n"),
    ('dotdot check dropped', R, "    if '..' in full.split('/'):\n        return dict(fields, status='unchecked', refused='dotdot_in_path'), None\n", ""),
    ('base check by string prefix', R, "if len(parts) <= len(base_parts) or parts[:len(base_parts)] != base_parts:", "if not os.path.normpath(full).startswith(base):"),
    ('base check dropped', R, "    if len(parts) <= len(base_parts) or parts[:len(base_parts)] != base_parts:\n        return dict(fields, status='unchecked', refused='outside_verified_base'), None\n", ""),
    ('intermediate non-directory passes', R, "if depth < len(below) and not stat.S_ISDIR(info.st_mode):", "if False:"),
    ('final non-regular file passes', R, "    if not stat.S_ISREG(info.st_mode):\n        return dict(fields, status='unchecked', refused='not_a_regular_file'), None\n    fields['size']", "    fields['size']"),
    ('read cap check dropped', R, "    if info.st_size > cap:\n        return dict(fields, status='truncated', complete=False, refused='over_read_cap', read_cap=cap), None\n", ""),
    ('.. allowed in site files', R, "or '..' in rel.split('/') or os.path.normpath(rel) != rel", ""),
    ('absolute site file allowed', R, "if os.path.isabs(rel) or ", "if "),
    ('source file outside source_root allowed', R, "or not full.startswith(plan['source_root'] + '/')", ""),
    ('hash cap raised', R, "HASH_CAP = 16 * 1024 * 1024", "HASH_CAP = 32 * 1024 * 1024"),
    ('hash cap off by one at the boundary', R, "if info.st_size > cap:", "if info.st_size >= cap:"),
    ('EACCES counted as absent', R, "'absent' if exc.errno == errno.ENOENT else 'denied'", "'absent'"),
    ('ENOENT counted as denied', R, "'absent' if exc.errno == errno.ENOENT else 'denied'", "'denied'"),
    ('entry cap raised', R, "ENTRY_CAP = 5000", "ENTRY_CAP = 6000"),
    ('entry cap does not stop', R, "                    if len(entries) >= ENTRY_CAP:\n                        truncated = True\n                        break\n", "                    if len(entries) >= ENTRY_CAP:\n                        truncated = True\n"),
    ('truncated listing called ok', R, "status='truncated' if incomplete else 'ok'", "status='ok'"),
    ('purelib past its cap still gives absence', R, "return 'purelib_listing_truncated', []", "return None, metadata_entries"),
    ('purelib past its cap still hashes startup files', R, "    if truncated:\n        # past", "    if False:\n        # past"),
    ('unreadable purelib still gives absence', R, "        return 'purelib_unreadable'", "        return None"),
    ('finder called for packages', R, "        found = sorted(entry for entry in metadata_entries if entry_matches(entry, name))\n", "        import importlib.metadata\n        list(importlib.metadata.distributions(name=name, path=[purelib]))\n        found = sorted(entry for entry in metadata_entries if entry_matches(entry, name))\n"),
    ('metadata read without the link check', R, "        fields, real = check_file(purelib, path, METADATA_CAP)\n", "        fields, real = {}, path\n"),
    ('metadata cap raised', R, "METADATA_CAP = 1024 * 1024", "METADATA_CAP = 2 * 1024 * 1024"),
    ('metadata cap not given to the check', R, "check_file(purelib, path, METADATA_CAP)", "check_file(purelib, path)"),
    ('missing metadata file counted as absent', R, "row.update(status='unchecked', refused='entry_without_metadata_file')", "row.update(status='absent')"),
    ('first candidate chosen', R, "            row.update(status='unchecked', refused='multiple_candidates')", "            row.update(status='ok', version=row['candidates'][0].get('version'))"),
    ('candidate cap ignored', R, "for entry in found[:CANDIDATE_CAP]]", "for entry in found]"),
    ('over candidate cap still resolved', R, "        elif len(found) > CANDIDATE_CAP:\n            row.update(status='truncated', complete=False)\n", ""),
    ('egg-link followed as if readable', R, "UNSUPPORTED_LAYOUTS = ('.egg', '.egg-link')", "UNSUPPORTED_LAYOUTS = ('.egg',)"),
    ('egg treated as readable', R, "    if entry.endswith(UNSUPPORTED_LAYOUTS):\n        return dict(item, status='unchecked', refused='unsupported_layout')\n", ""),
    ('egg-info directory not read', R, "path = full + '/PKG-INFO' if stat.S_ISDIR(info.st_mode) else full  # judged", "path = full  # judged"),
    ('egg-info judged by following the link again', R, "            info = os.lstat(full)\n", "            os.path.isdir(full)\n            info = os.lstat(full)\n"),
    ('egg-info judged with stat', R, "            info = os.lstat(full)\n", "            info = os.stat(full)\n"),
    ('name mismatch accepted', R, "if normalized(names[0]) != normalized(package):", "if False:"),
    ('package prefix matches', R, "pattern + r'(-[0-9].*)?', stem", "pattern + r'.*', stem"),
    ('body parsed as headers', R, "        if not line:\n            break\n        key, colon", "        key, colon"),
    ('duplicate headers accepted', R, "if len(names) != 1 or len(versions) != 1:", "if not names or not versions:"),
    ('read past the remaining bytes', R, "handle.read(min(1 << 20, cap - total))", "handle.read(1 << 20)"),
    ('buffered read', R, "'rb', buffering=0)", "'rb')"),
    ('partial SHA reported', R, "'sha256': digest.hexdigest() if complete else None", "'sha256': digest.hexdigest()"),
    ('growth not looked at', R, "complete = total == size_at_open == size_after", "complete = total == size_at_open"),
    ('size at open not looked at', R, "complete = total == size_at_open == size_after", "complete = total == size_after"),
    ('partial read called ok in hash rows', R, "complete=got['complete'], status='ok' if got['complete'] else 'truncated'", "complete=True, status='ok'"),
    ('startup files past 64 still read', R, "chosen = sorted(names)[:PTH_FILE_CAP]", "chosen = sorted(names)"),
    ('startup files over 64 called ok', R, "status='ok' if within_cap else 'truncated'", "status='ok'"),
    ('startup head cap raised', R, "PTH_TEXT_CAP = 4 * 1024", "PTH_TEXT_CAP = 8 * 1024"),
    ('unnamed customize file taken', R, "STARTUP_NAMES = ('sitecustomize.py', 'usercustomize.py')", "STARTUP_NAMES = ('sitecustomize.py', 'usercustomize.py', 'other_customize.py')"),
    ('startup note dropped', R, "STARTUP_NOTE = 'startup configuration clue only; does not prove every startup hook was covered'", "STARTUP_NOTE = 'covers startup'"),
    ('bound SHA not compared', N, "if hashlib.sha256(payload).hexdigest() != BOUND_STDIN[args.variant]:", "if False:"),
    ('heavy list narrowed: numpy', R, ", 'omegaconf', 'numpy')", ", 'omegaconf')"),
    ('heavy list narrowed: hydra', R, "'lightning_fabric', 'hydra', ", "'lightning_fabric', "),
    ('heavy check looks at full names only', R, "{name.split('.')[0] for name in sys.modules}", "set(sys.modules)"),
    ('heavy module does not change the exit', R, "return 4 if refused else 0", "return 0"),
    ('startup evidence dropped', R, "'heavy_modules_at_script_start': STARTUP_HEAVY", "'heavy_modules_at_script_start': []"),
    ('status not enforced', R, "if row.get('status') not in STATUSES:", "if False:"),
    ('status outside the set emitted', R, "emit({'kind': 'listing_note', 'status': 'ok',", "emit({'kind': 'listing_note', 'status': 'fine',"),
    ('text cap not applied', R, "complete = got['complete'] and got['bytes_read'] <= cap", "complete = True"),
    ('nvidia-smi moved off first', R, "    section('nvidia_smi', run_command, 'nvidia_smi', NVIDIA_SMI)\n    section('date', run_command, 'date', DATE)\n", "    section('date', run_command, 'date', DATE)\n    section('nvidia_smi', run_command, 'nvidia_smi', NVIDIA_SMI)\n"),
    ('nvidia-smi failure is fatal', R, "    except OSError as exc:\n        emit(dict(row, **failure(exc)))\n        return\n    cap_hit", "    except OSError as exc:\n        raise SystemExit(7)\n    cap_hit"),
    ('non-zero command called ok', R, "status = 'denied' if done.returncode != 0 else", "status ="),
    ('date command changed', R, "DATE = ['date', '--iso-8601=seconds']", "DATE = ['timedatectl', 'show']"),
    ('torch.cuda call added', R, "'compiled_cuda': torch.version.cuda,", "'compiled_cuda': torch.cuda.is_available(),"),
    ('raw file name breaks stdout', R, "ensure_ascii=True", "ensure_ascii=False"),
    ('-S deleted from the remote command', N, "bin/python -B -I -S -'", "bin/python -B -I -'"),
    ('-I deleted from the remote command', N, "bin/python -B -I -S -'", "bin/python -B -S -'"),
    ('approval line shared between variants', N, "if args.approval != APPROVAL_LINES[args.variant]:", "if args.approval not in APPROVAL_LINES.values():"),
    ('approval not compared', N, "if args.approval != APPROVAL_LINES[args.variant]:", "if False:"),
    ('order gate off', N, "if not args.cl90_p2_ended_or_waived:", "if False:"),
    ('order gate default on', N, "parser.add_argument('--cl90-p2-ended-or-waived', action='store_true')", "parser.add_argument('--cl90-p2-ended-or-waived', action='store_false')"),
    ('second attempt allowed', N, "    if os.path.exists(attempt):\n", "    if False:\n"),
    ('timeout loses the evidence', N, "except subprocess.TimeoutExpired as exc:", "except ZeroDivisionError as exc:"),
    ('missing done row accepted', N, "return 0 if returncode == 0 and has_done else 1", "return 0 if returncode == 0 else 1"),
    ('ssh without confirmation', N, "if not (args.confirmed and args.confirmed.strip()):", "if False:"),
    ('stdin file mismatch accepted', N, "        if handle.read() != payload:\n            print(json.dumps({'status': 'REFUSED', 'why': '%s differs", "        if False:\n            print(json.dumps({'status': 'REFUSED', 'why': '%s differs"),
]


def run_suite(tool):
    env = dict(os.environ, CL92_TOOL_DIR=tool, PYTHONDONTWRITEBYTECODE='1')
    done = subprocess.run([sys.executable, '-B', os.path.join(HERE, 'test_server_env_read.py')], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, timeout=900)
    return done.returncode, done.stdout.decode('utf-8', 'replace')


def prepare(tool, file_name, old, new):
    for name in os.listdir(TOOL):
        if name.endswith(('.py', '.json')):
            shutil.copy(os.path.join(TOOL, name), tool)
    if file_name:
        path = os.path.join(tool, file_name)
        with open(path, encoding='utf-8', newline='') as handle:
            text = handle.read()
        if text.count(old) < 1:
            raise SystemExit('mutation does not apply: %r' % old[:70])
        with open(path, 'w', encoding='utf-8', newline='') as handle:
            handle.write(text.replace(old, new))
    for name in ('stdin_metadata_only.py', 'stdin_import_torch.py'):
        os.remove(os.path.join(tool, name))
    done = subprocess.run([sys.executable, '-B', os.path.join(tool, N), '--write-stdin'], check=True, stdout=subprocess.PIPE)
    shas = json.loads(done.stdout.decode('utf-8'))
    path = os.path.join(tool, N)
    with open(path, encoding='utf-8', newline='') as handle:
        text = handle.read()
    bound = "BOUND_STDIN = {'metadata': '%s', 'import-torch': '%s'}" % (shas['stdin_metadata_only.py'], shas['stdin_import_torch.py'])
    text, count = re.subn(r"BOUND_STDIN = \{[^}]*\}", bound, text, count=1)
    if count != 1:
        raise SystemExit('no BOUND_STDIN in the runner copy')
    with open(path, 'w', encoding='utf-8', newline='') as handle:
        handle.write(text)


def main():
    shard, shards = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) == 3 else (0, 1)  # a long run can go in parallel parts
    results = []
    with tempfile.TemporaryDirectory(prefix='cl92mut', dir='/tmp') as base:
        os.mkdir(os.path.join(base, 'baseline'))
        prepare(os.path.join(base, 'baseline'), None, None, None)
        code, output = run_suite(os.path.join(base, 'baseline'))
        if code != 0:
            print(output)
            raise SystemExit('unmutated copy fails: mutation results would mean nothing')
        for number, (label, file_name, old, new) in enumerate(MUTATIONS[shard::shards]):
            tool = os.path.join(base, 'm%02d' % number)
            os.mkdir(tool)
            prepare(tool, file_name, old, new)
            code, output = run_suite(tool)
            failing = sorted({line.split()[1] for line in output.splitlines() if line.startswith(('FAIL:', 'ERROR:'))})
            results.append({'mutation': label, 'file': file_name, 'caught': code != 0, 'failing_tests': failing})
            print(('caught  ' if code != 0 else 'SURVIVED') + ' ' + label + ' <- ' + ','.join(failing[:3]), flush=True)
    caught = sum(r['caught'] for r in results)
    print(json.dumps({'total': len(results), 'caught': caught, 'survived': [r['mutation'] for r in results if not r['caught']]}, ensure_ascii=False))
    return 0 if caught == len(results) else 1


if __name__ == '__main__':
    sys.exit(main())
