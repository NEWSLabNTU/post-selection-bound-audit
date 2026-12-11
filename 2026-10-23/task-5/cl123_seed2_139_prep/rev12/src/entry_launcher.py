#!/usr/bin/env python3
"""CL v0.94 launcher: the environment and interpreter constraints, applied before the training interpreter starts (13:20 point 4).

Standard library only; it never imports torch, numpy or Lightning, and run itself with -B -I -S so no .pth executes here.
It sets or checks the named variables, checks the interpreter, the entry code and the four accepted .pth files by SHA, then
replaces itself with the bound interpreter under normal site (13:38 point 2).  The .pth files are recorded, not changed, and
not claimed safe.  Nothing else in the environment is removed or changed; only one marker variable is added (rev12: and, when
cpu_numerics_env is a map, the CPU numerics names it lists).

It writes no file: nothing may exist before the reservation.  The record travels in CL94_LAUNCH_RECORD and the entry stores
it once its budget guard exists.

usage: entry_launcher.py --config C --config-sha256 S --mode M [other train_entry.py arguments]
exit: 8 refused before start; otherwise this process has become the entry."""
import hashlib
import json
import os
import subprocess
import sys

RECORD_VARIABLE = 'CL94_LAUNCH_RECORD'
RECORD_SCHEMA = 'cl94-launch-record-v1'
INTERPRETER_ARGS = ('-B',)  # normal site: no -S, -I, -E or -s, by construction
ACCEPTED_PTH = ('__editable__.metadrive_simulator-0.4.3.pth', '__editable__.scenarionet-0.0.1.pth',
                '_cuda_bindings_redirector.pth', 'distutils-precedence.pth')  # 13:38 point 2; CL92 L7-L10
PENDING = '__PENDING_DECISION__'
EXIT_LAUNCH = 8
ENTRY_SCRIPT = 'train_entry.py'


class LaunchRefused(RuntimeError):
    pass


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


def field(doc, name, mode):
    """A pending field is refused here too; only test mode may take a synthetic value."""
    entry = (doc.get('fields') or {}).get(name)
    value = entry.get('value', PENDING) if isinstance(entry, dict) else PENDING
    if value == PENDING and mode == 'test':
        value = (doc.get('synthetic_test_values') or {}).get(name, PENDING)
    if value == PENDING:
        raise LaunchRefused('field %s is still pending' % name)
    return value


def check_pth(bindings):
    """Exactly the four accepted files, each by SHA; a fifth or a changed one stops the launch."""
    purelib, files = bindings.get('purelib'), bindings.get('files')
    if not isinstance(purelib, str) or not isinstance(files, dict) or set(files) != set(ACCEPTED_PTH):
        raise LaunchRefused('site_pth_bindings must bind the purelib and exactly %s' % (ACCEPTED_PTH,))
    if not os.path.isdir(purelib):
        raise LaunchRefused('purelib is not a directory: %s' % purelib)
    found = sorted(n for n in os.listdir(purelib) if n.endswith('.pth'))
    if found != sorted(ACCEPTED_PTH):
        raise LaunchRefused('.pth files in purelib differ from the accepted four: %s' % found)
    out = {}
    for name, want in sorted(files.items()):
        path = os.path.join(purelib, name)
        got = sha256_file(path)
        if got != want:
            raise LaunchRefused('%s: expected %s, found %s' % (name, want, got))
        out[name] = {'path': path, 'sha256': got}
    return {'purelib': purelib, 'files': out, 'policy': 'normal_site'}


def apply_env(required, environ):
    """Set an unset name; check a set one.  A name already set to another value is refused, never silently overwritten."""
    if not isinstance(required, dict):
        raise LaunchRefused('required_process_env must be a map')
    child = dict(environ)
    record = {}
    for name, value in sorted(required.items()):
        if not isinstance(value, str):
            raise LaunchRefused('required_process_env %s must be a string' % name)
        if name not in environ:
            child[name] = value
            record[name] = {'value': value, 'action': 'set'}
        elif environ[name] == value:
            record[name] = {'value': value, 'action': 'verified'}
        else:
            raise LaunchRefused('environment variable %s is already set to another value' % name)
    return child, record


CPU_NUMERICS_KEYS = ('ATEN_CPU_CAPABILITY', 'MKL_CBWR')  # rev12; the same names as entry_config.CPU_NUMERICS_KEYS (standard library only here)


def cpu_numerics_field(doc, mode):
    """rev12: the launcher acts on cpu_numerics_env only when the config holds a value for it.  A missing or pending field leaves the
    environment as rev11 does; the entry itself refuses such a config before any heavy import (outside the imports-only stop point,
    which reads only IMPORTS_ONLY_FIELDS and never this one)."""
    try:
        return field(doc, 'cpu_numerics_env', mode)
    except LaunchRefused:
        return None


def apply_cpu_numerics(spec, environ, child):
    """rev12.  null: nothing is read or changed and None is returned (rev11).  A map: each listed name is written into the child
    environment (an equal value already set is verified; another value is refused, never overwritten); an unlisted one that is set is
    refused, since the entry would refuse it.  Returns the record for the launch record."""
    if spec is None:
        return None
    if not isinstance(spec, dict) or set(spec) - set(CPU_NUMERICS_KEYS) or not all(isinstance(v, str) and v for v in spec.values()):
        raise LaunchRefused('cpu_numerics_env must be null or a map of %s to strings' % (CPU_NUMERICS_KEYS,))
    record = {}
    for name in CPU_NUMERICS_KEYS:
        if name in spec:
            if name not in environ:
                child[name] = spec[name]
                record[name] = {'value': spec[name], 'action': 'set'}
            elif environ[name] == spec[name]:
                record[name] = {'value': spec[name], 'action': 'verified'}
            else:
                raise LaunchRefused('environment variable %s is already set to another value' % name)
        elif name in environ:
            raise LaunchRefused('environment variable %s is set and cpu_numerics_env does not list it' % name)
        else:
            record[name] = {'action': 'absent'}
    return record


def check_code(entry_dir, bound):
    if not isinstance(bound, dict) or ENTRY_SCRIPT not in bound:
        raise LaunchRefused('entry_code_sha256 must bind %s' % ENTRY_SCRIPT)
    for name, want in sorted(bound.items()):
        got = sha256_file(os.path.join(entry_dir, name))
        if got != want:
            raise LaunchRefused('entry code %s: expected %s, found %s' % (name, want, got))


def build(argv, environ, entry_dir):
    """Everything short of starting the interpreter; returns (child argv, child environment, record)."""
    try:
        at = argv.index('--config')
        config_path = argv[at + 1]
        config_sha = argv[argv.index('--config-sha256') + 1]
        mode = argv[argv.index('--mode') + 1]
    except (ValueError, IndexError):
        raise LaunchRefused('needs --config, --config-sha256 and --mode')
    got = sha256_file(config_path)
    if got != config_sha:
        raise LaunchRefused('config SHA %s differs from --config-sha256' % got)
    with open(config_path, encoding='utf-8') as handle:
        doc = json.load(handle)
    interpreter = field(doc, 'interpreter_path', mode)
    if not isinstance(interpreter, str) or not os.path.isabs(interpreter) or not os.path.isfile(interpreter):
        raise LaunchRefused('interpreter_path is not an absolute existing file: %s' % interpreter)
    pth = check_pth(field(doc, 'site_pth_bindings', mode))
    check_code(entry_dir, field(doc, 'entry_code_sha256', mode))
    child_env, env_record = apply_env(field(doc, 'required_process_env', mode), environ)
    cpu_record = apply_cpu_numerics(cpu_numerics_field(doc, mode), environ, child_env)  # rev12
    record = {'schema': RECORD_SCHEMA, 'launcher_sha256': sha256_file(os.path.abspath(__file__)), 'config_sha256': got, 'mode': mode,
              'interpreter_path': interpreter, 'interpreter_realpath': os.path.realpath(interpreter),
              'interpreter_args': list(INTERPRETER_ARGS), 'entry_script': os.path.join(entry_dir, ENTRY_SCRIPT),
              'required_process_env': env_record, 'site_pth': pth}
    if cpu_record is not None:  # rev12: a null field leaves the record rev11's
        record['cpu_numerics_env'] = cpu_record
    child_env[RECORD_VARIABLE] = json.dumps(record, sort_keys=True, ensure_ascii=False, separators=(',', ':'))
    child = [interpreter] + list(INTERPRETER_ARGS) + [record['entry_script']] + list(argv)
    return child, child_env, record


def start(child, child_env):
    """POSIX replaces this process, so no parent stays behind for the ledger's reference scan.  Elsewhere: local tests only."""
    if os.name == 'posix':
        os.execve(child[0], child, child_env)
    return subprocess.call(child, env=child_env)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    entry_dir = os.path.dirname(os.path.abspath(__file__))
    try:
        child, child_env, _record = build(argv, os.environ, entry_dir)
    except LaunchRefused as exc:
        print(json.dumps({'refused': str(exc), 'exit_code': EXIT_LAUNCH}, ensure_ascii=False, sort_keys=True))
        return EXIT_LAUNCH
    return start(child, child_env)


if __name__ == '__main__':
    sys.exit(main())
