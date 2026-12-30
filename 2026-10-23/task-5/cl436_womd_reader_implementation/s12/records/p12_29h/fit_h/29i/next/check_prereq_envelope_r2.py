"""Check the transport-only successor. No payload execution or host activity."""
import ast
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[6]
LAUNCH = (
    b'exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python '
    b"-I -B - <<'P12_AB_PREREQ_PY'\n"
)
PREAMBLE = (
    b'nvidia-smi --help >/dev/null 2>&1 || exit $?\n'
    b"export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null\n"
    b'ulimit -c 0 || exit $?\n'
)


def require(role, observed, expected):
    print(f'{role}: observed={observed!r} expected={expected!r}', flush=True)
    if observed != expected:
        raise ValueError(role)


def expected(original):
    shebang, launch, body = original.split(b'\n', 2)
    require('original_launch_bytes_bound', launch + b'\n' == LAUNCH, True)
    require('old_payload_delimiter', body.endswith(b'\nP12_AB_PREREQ_PY\n'), True)
    return shebang + b'\n' + PREAMBLE + LAUNCH.replace(b'-I -B', b'-IBS') + body


def wrapper_rules():
    source = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py'
    result = {}
    for statement in ast.parse(source.read_text(encoding='utf-8')).body:
        if isinstance(statement, ast.Assign) and len(statement.targets) == 1:
            dst = statement.targets[0]
            if isinstance(dst, ast.Name) and dst.id in ('DENY', 'RM'):
                result[dst.id] = re.compile(ast.literal_eval(statement.value.args[0]))
    return result


def main():
    original = (ROOT / 'ab_p12_prereq_29i.sh').read_bytes()
    revision = (ROOT / 'ab_p12_prereq_29i_r2.sh').read_bytes()
    want = expected(original)
    require('envelope_exact', revision == want, True)
    body = lambda raw: raw.split(b"<<'P12_AB_PREREQ_PY'\n", 1)[1]
    require('python_body_and_delimiter_identical', body(revision) == body(original), True)
    rules = wrapper_rules()
    require('original_wrapper_guard_rules', set(rules) == {'DENY', 'RM'}, True)
    require('original_wrapper_static_guard_allows_bytes',
            not any(pattern.search(revision.decode('ascii')) for pattern in rules.values()), True)

    for role, old, new in (
        ('first_guard', b'nvidia-smi --help', b'nvidia-smi'),
        ('cuda_visibility', b"CUDA_VISIBLE_DEVICES=''", b"CUDA_VISIBLE_DEVICES='0'"),
        ('cuda_cache', b'CUDA_CACHE_DISABLE=1', b'CUDA_CACHE_DISABLE=0'),
        ('cache_location', b'XDG_CACHE_HOME=/dev/null', b'XDG_CACHE_HOME=/tmp'),
        ('core_limit', b'ulimit -c 0', b'ulimit -c 1'),
        ('no_site_flag', b'python -IBS', b'python -IB'),
        ('unchanged_projection', b"'input_digests_checked': False", b"'input_digests_checked': True"),
    ):
        require('single_change_rejected_' + role, revision.replace(old, new, 1) != want, True)


if __name__ == '__main__':
    main()
