"""Puts one answer to a HOLD of the first read, and keeps the division the owner gave on 2026-12-23: stage, finish and check are answered by the session,
accept and end only by the owner. The program of the read does not check who answers; this tool does, as far as a tool can.
Usage, on the host of the run:
  <python> -B -s answer41.py <root> HOLD_<seed>_<k>.json stage|finish|check session
  <python> -B -s answer41.py <root> HOLD_<seed>_<k>.json accept|end owner <file with the owner's own words, naming the seed>
                                                         stage|check owner <the same>    a second time at the same place, when the owner orders it
  <python> -B -s answer41.py <root> STATE_<seed>_<k>.json accept owner <file with the owner's own words, naming the seed>    the hand-over after a death: the last STATE,
                                                         only after the line of the parent for this seed was given and asked for it
The owner's words must hold the eight digits of the seed and the English word. Each question needs words of its own: a file used before is refused, so save the
words with the time they were said. Like look41.py this file must not lie in the folder of the program.
It refuses: any word of the session with less than 5 GB free; words of the owner that hold a no or a second one of the five words; a word the HOLD does not allow; stage or check a second time at the same place of a seed without the owner's words; stage after the digest of a label file was refused, without them; accept or end without the owner's words; an answer
that is there already. It prints the file it wrote. It changes and takes away nothing."""
import json
import shutil
import sys
from hashlib import sha256
from pathlib import Path


def said_by(p):
    """The digests of the states a closing asked a person about."""
    out = []
    for x in p.read_bytes().split(b'\n')[:-1] if p.exists() else ():
        try:
            out.append(json.loads(x).get('hold'))
        except ValueError:
            pass
    return out


def main(root, name, word, who, words=None):
    root = Path(root)
    sys.dont_write_bytecode = True                       # nothing may be added to the folder of the program
    sys.path.insert(0, json.loads((root / 'admin' / 'RELEASE.json').read_bytes())['code_root'])
    from store41 import need, put, wire
    b = (root / 'admin' / name).read_bytes()
    x, seed = json.loads(b), name.split('_')[1]
    need(str(x['seed']) == seed, 'seed')
    if name.startswith('STATE'):
        states = sorted((root / 'admin').glob('STATE_%s_*.json' % seed), key=lambda p: int(p.stem.split('_')[2]))
        need(states[-1].name == name and word == 'accept', 'only_accept_on_the_last_state')
        need(not (root / 'admin' / ('HANDED_%s.json' % seed)).exists(), 'handed_already')
        asked = [y for p in (root / 'admin').glob('START_%s_*.json' % seed) if json.loads(p.read_bytes())['argv'][-1] == 'close' for y in said_by(root / 'admin' / (p.stem[6:] + '.out'))]
        need(sha256(b).hexdigest() in asked, 'give_the_line_of_the_parent_for_this_seed_first')       # the order is taken once; on a STATE nobody asked for it would be lost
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
    need(who == 'owner' or shutil.disk_usage(root).free >= 5e9, 'less_than_5_GB_free_answer_nothing_report')
    if who == 'owner':
        need(words, 'only_the_owner')
        said = Path(words).read_bytes()
        text = said.decode('utf-8')
        need(seed in text and word in text, 'the_words_name_neither_seed_nor_word')
        need(sum(w in text for w in ('stage', 'finish', 'check', 'accept', 'end')) == 1 and not any(w in text for w in ('不', '别', '別', '先')), 'the_words_can_be_read_otherwise_ask_for_the_plain_sentence')
        by = 'owner, own words sha256 ' + sha256(said).hexdigest()
        need(all(json.loads(p.read_bytes()).get('by') != by for p in (root / 'orders').glob('ORDER_*.json')), 'these_words_answered_another_question_ask_again')
    else:
        need(who == 'session', 'who')
        by = 'the executing session, by the rule of the owner of 2026-12-23'
    pin = put(root / 'orders' / out, wire(dict(seed=int(seed), hold=sha256(b).hexdigest(), action=word, by=by)))
    print('written', root / 'orders' / out, pin, 'action', word, 'to', name, sha256(b).hexdigest())


if __name__ == '__main__':
    main(*sys.argv[1:6])
