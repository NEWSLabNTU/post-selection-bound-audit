"""After both calls: re-hash the delivered files and the inputs, and check the two records against the files and each
other. Prints observed and expected; never prints the answers' contents."""
import hashlib, importlib.util, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cc', os.path.join(HERE, 'call_consult_r2.py'))
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)
_, _, _, message = cc.build_message()  # stops if the dispatch or any of the four inputs changed
want_msg = cc.sha(message.encode('utf-8'))
bad = n = 0


def show(name, obs, exp):
    global bad, n
    n += 1
    bad += obs != exp
    print('%s: observed %r expected %r %s' % (name, obs, exp, 'OK' if obs == exp else 'FAIL'))


for which, cfg in cc.CFG.items():
    d = os.path.join(cc.TASK, cfg['outdir'])
    tb, rb, wb = (open(os.path.join(d, cfg[k]), 'rb').read() for k in ('text', 'record', 'raw'))
    rec, raw = json.loads(rb), json.loads(wb)
    show(which + ' response sha in record', rec['response_sha256'], cc.sha(tb))
    show(which + ' raw sha in record', rec['raw_sha256'], cc.sha(wb))
    if which == 'fable':
        from_raw = ''.join(b['text'] for b in raw['content'] if b['type'] == 'text')
    else:
        from_raw = ''.join(c['text'] for o in raw['output'] if o['type'] == 'message' for c in o['content'] if c['type'] == 'output_text')
        show('gpt effort returned', rec['reasoning_returned']['effort'], 'max')
    show(which + ' response file equals text in raw reply', tb == from_raw.encode('utf-8'), True)
    show(which + ' user message sha', rec['user_message_sha256'], want_msg)
    show(which + ' message in body matches', rec['user_message_in_body_matches'], True)
    show(which + ' model returned', rec['model_returned'], cfg['model'])
    show(which + ' finish reason', rec['finish_reason'], cfg['ok'])
    show(which + ' attempts', len(rec['attempts']), 1)
    show(which + ' key-like strings in saved files', len(re.findall(rb'sk-[A-Za-z0-9_\-]{16,}', tb + rb + wb)), 0)
    u = rec['usage']
    det = u['output_tokens_details']
    print('FACTS %s: %s -> %s, %.1f s | in %d out %d reasoning %d | %d bytes %d chars\n  %s  %s\n  %s  %s' % (
        which, rec['request_start'], rec['request_end'], rec['elapsed_s'], u['input_tokens'], u['output_tokens'],
        det.get('thinking_tokens', det.get('reasoning_tokens')), len(tb), rec['response_chars'],
        cc.sha(tb), os.path.join(cfg['outdir'], cfg['text']), cc.sha(rb), os.path.join(cfg['outdir'], cfg['record'])))
print('compared %d items, mismatches %d' % (n, bad))
sys.exit(1 if bad else 0)
