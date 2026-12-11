"""Pure local serialization only: prints candidate stdin; never opens SSH."""
import argparse
import hashlib
from pathlib import Path
import v0_collect


def build(unit):
    v0_collect.unit_name(unit)
    source = Path(v0_collect.__file__).read_text(encoding='utf-8')
    body = v0_collect.scope_code()
    # Functions are defined, not invoked, when the payload source is compiled.
    text = ('import os,sys\n'
            'os.environ.update(PYTHONDONTWRITEBYTECODE="1",CUDA_VISIBLE_DEVICES="",'
            'OMP_NUM_THREADS="1",MKL_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",'
            'NUMEXPR_NUM_THREADS="1",VECLIB_MAXIMUM_THREADS="1")\n'
            'ns={"__name__":"v0_stdin_payload"}\n'
            'exec(compile('+repr(source)+',"<approved-v0-collector>","exec"),ns)\n'
            'raise SystemExit(ns["collect"]('+repr(unit)+','+repr(body)+'))\n')
    return text


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--unit',type=v0_collect.unit_name,required=True)
    parser.add_argument('--sha-only',action='store_true')
    args=parser.parse_args();text=build(args.unit)
    print(hashlib.sha256(text.encode()).hexdigest() if args.sha_only else text,end='\n' if args.sha_only else '')
