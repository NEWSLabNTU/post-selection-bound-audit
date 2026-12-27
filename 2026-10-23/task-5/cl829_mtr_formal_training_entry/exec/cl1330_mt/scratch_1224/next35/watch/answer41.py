"""Puts one answer to a HOLD of the first read, and keeps the division the owner gave on 2026-12-23: stage, finish and check are answered by the session,
accept and end only by the owner. The program of the read does not check who answers; this tool does, as far as a tool can.
Usage, on the host of the run:
  <python> -B -s answer41.py <root> HOLD_<seed>_<k>.json stage|finish|check session
  <python> -B -s answer41.py <root> HOLD_<seed>_<k>.json accept|end owner <file with the owner's own words, naming the seed>
                                                         stage|check owner <the same>    a second time at the same place, when the owner orders it
  <python> -B -s answer41.py <root> STATE_<seed>_<k>.json accept owner <file with the owner's own words, naming the seed>    the hand-over after a death: the last STATE
It refuses: a word the HOLD does not allow; stage or check a second time at the same place of a seed without the owner's words; stage after the digest of a label file was refused, without them; accept or end without the owner's words; an answer
that is there already. It prints the file it wrote. It changes and takes away nothing."""
import json
import sys
from hashlib import sha256
from pathlib import Path


def main(root, name, word, who, words=None):
    root = Path(root)
    sys.path.insert(0, json.loads((root / 'admin' / 'RELEASE.json').read_bytes())['code_root'])
    from store41 import need, put, wire
    b = (root / 'admin' / name).read_bytes()
    x, seed = json.loads(b), name.split('_')[1]
    need(str(x['seed']) == seed, 'seed')
    if name.startswith('STATE'):
        states = sorted((root / 'admin').glob('STATE_%s_*.json' % seed), key=lambda p: int(p.stem.split('_')[2]))
        need(states[-1].name == name and word == 'accept', 'only_accept_on_the_last_state')
        need(not (root / 'admin' / ('HANDED_%s.json' % seed)).exists(), 'handed_already')
        out = 'ORDER_%s_close.json' % seed
    else:
        need(word in x['allowed'], 'word_not_allowed')
        f = x.get('fault') or {}
        need(who == 'owner' or word != 'stage' or f.get('category') not in ('file_digest', 'file_changed') or all(w[0] != 'labels41.py' for w in f['where']),
             'the_digest_of_a_label_file_was_refused_ask_the_owner')
        out = name.replace('HOLD', 'ORDER')
        for p in (root / 'orders').glob('ORDER_%s_*.json' % seed):
            h = root / 'admin' / p.name.replace('ORDER', 'HOLD')
            if who != 'owner' and word in ('stage', 'check') and h.exists() and json.loads(p.read_bytes())['action'] == word:
                need(json.loads(h.read_bytes())['state'] != x['state'], 'second_time_at_the_same_place_ask_the_owner')
    need(word not in ('accept', 'end') or who == 'owner', 'only_the_owner')
    if who == 'owner':
        need(words, 'only_the_owner')
        said = Path(words).read_bytes()
        need(seed in said.decode('utf-8') and word in said.decode('utf-8'), 'the_words_name_neither_seed_nor_word')
        by = 'owner, own words sha256 ' + sha256(said).hexdigest()
    else:
        need(who == 'session', 'who')
        by = 'the executing session, by the rule of the owner of 2026-12-23'
    pin = put(root / 'orders' / out, wire(dict(seed=int(seed), hold=sha256(b).hexdigest(), action=word, by=by)))
    print('written', root / 'orders' / out, pin, 'action', word, 'to', name, sha256(b).hexdigest())


if __name__ == '__main__':
    main(*sys.argv[1:6])
