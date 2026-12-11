import argparse
from .common import config


def main():
    p = argparse.ArgumentParser(description='Unchanged184D+BCE2RankNet cross-backbone validation')
    p.add_argument('command', choices=['lock', 'export-wf', 'audit', 'features', 'sanity', 'gains', 'train', 'report', 'relevance'])
    p.add_argument('--config', required=True)
    p.add_argument('--model', choices=['SF', 'WF'])
    a = p.parse_args()
    c = config(a.config)
    if a.command == 'lock':
        from .panel import lock
        lock(c)
    elif a.command == 'export-wf':
        from .extract_wayformer import export
        export(c)
    elif a.command == 'audit':
        from .panel import alignment
        alignment(c)
    elif a.command == 'features':
        from .frontend import prepare_features
        prepare_features(c)
    elif a.command in ('sanity', 'gains', 'train'):
        p.error('--model is required') if a.model is None else None
        if a.command == 'sanity':
            from .sanity import native
            native(c, a.model)
        elif a.command == 'gains':
            from .gains import generate
            generate(c, a.model)
        else:
            from .train import train
            train(c, a.model)
    elif a.command == 'report':
        from .report import evaluate
        evaluate(c)
    else:
        from .relevance import analyze
        analyze(c)


if __name__ == '__main__':
    main()
