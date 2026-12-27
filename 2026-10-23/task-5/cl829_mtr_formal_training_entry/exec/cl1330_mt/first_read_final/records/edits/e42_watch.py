"""Edit 42: what the second look at the watch tools found (wf_0d4167fd-437). Neither tool is part of code/."""
from pathlib import Path
W = Path(__file__).resolve().parents[2] / 'watch'


def edit(name, *pairs):
    t = (W / name).read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:90])
        t = t.replace(a, b)
    (W / name).write_text(t, 'utf-8', newline='\n')


edit('look41.py',
     # the spare disk may be there and not answer: the look goes on without it and says so
     ("    d = read(a / 'RELEASE.json')[0]\n    spare = None if d['spare_root'] == 'none' else Path(d['spare_root']) / d['run']\n    return [x['arm'] for f in (a, spare) if f for x in rows(f / ('STORE_%s.jsonl' % s)) if x['event'] == 'sealed']\n",
      "    d, out = read(a / 'RELEASE.json')[0], [x['arm'] for x in rows(a / ('STORE_%s.jsonl' % s)) if x['event'] == 'sealed']\n    if d['spare_root'] != 'none':\n        try:\n            out += [x['arm'] for x in rows(Path(d['spare_root']) / d['run'] / ('STORE_%s.jsonl' % s)) if x['event'] == 'sealed']\n        except OSError:\n            pass                                         # said below, with the free space\n    return out\n"),
     # any start that computes and is alive can still be asked, also behind a later line of the parent that was refused
     ("    \"\"\"Can an order to a question of this seed still be read: its last start has no EXIT, is no closing, and its process is there.\"\"\"\n    p = max(a.glob('START_%s_*.json' % s), key=lambda p: int(p.stem[-2:]))\n    argv = tuple(read(p)[0]['argv'])\n    return not (a / p.name.replace('START', 'EXIT')).exists() and argv[-1] != 'close' and (alive is None or argv in alive)\n",
      "    \"\"\"Can an order to a question of this seed still be read: one of its starts has no EXIT, is no closing, and its process is there.\"\"\"\n    return any(running(a, p, alive) and read(p)[0]['argv'][-1] != 'close' for p in a.glob('START_%s_*.json' % s))\n"),
     ("def waiting(a, s, alive):\n", "def running(a, start, alive):\n    return not (a / start.name.replace('START', 'EXIT')).exists() and (alive is None or tuple(read(start)[0]['argv']) in alive)\n\n\ndef joined(p):\n    \"\"\"A joint step that counts for the parent: its acceptance came to an end and refused nothing.\"\"\"\n    return read(p)[0].get('acceptance') in (0, 2, 3)\n\n\ndef waiting(a, s, alive):\n"),
     ("any(p.stat().st_mtime >= start.stat().st_mtime for p in a.glob('JOINT_step_*.json'))", "any(p.stat().st_mtime >= start.stat().st_mtime and joined(p) for p in a.glob('JOINT_step_*.json'))"),
     # a step that is gone: its own words; a death that a later line already takes care of is not reported again
     ("            codes += [5] * (there is False and not out.exists() and not over(a, p))\n",
      "            if there is False:\n                lines += ['  it said ' + w for w in words(a / (name + '.out'))]\n            later = (a / ('START_%s_%02d.json' % (name[:-3], int(name[-2:]) + 1))).exists()\n            codes += [5] * (there is False and not later and not out.exists() and not over(a, p))\n"),
     ("        gone = (a / starts[-1].name.replace('START', 'EXIT')).exists() or alive is not None and tuple(read(starts[-1])[0]['argv']) not in alive\n", "        gone = not any(running(a, p, alive) for p in starts)\n"),
     ("it closes the seed or refuses with attempt_consumed (spent)'", "it closes the seed or refuses with attempt_consumed or nothing_to_close (spent)'"),
     # the EXIT of the newest start, not of an older one
     ("h, last = read(a / ('HANDED_%s.json' % s))[0], (sorted(a.glob('EXIT_%s_*.json' % s)) or [None])[-1]\n", "h, last = read(a / ('HANDED_%s.json' % s))[0], a / starts[-1].name.replace('START', 'EXIT')\n            last = last if last.exists() else None\n"),
     ("    joint = any(a.glob('JOINT_step_*.json'))\n", "    for p in sorted(a.glob('JOINT_step_*.json')):\n        lines.append('joint step: %s, acceptance %s%s' % (p.name, read(p)[0].get('acceptance'), '' if joined(p) else '   <- NOT DONE: REPORT; it reads no label, nothing is spent'))\n    joint = any(joined(p) for p in a.glob('JOINT_step_*.json'))\n"),
     ("    lines.append('free at the run %.0f GB%s' % (shutil.disk_usage(root).free / 1e9, ', on the spare disk %.0f GB' % (shutil.disk_usage(spare).free / 1e9) if spare and spare.exists() else ', the spare disk is not there' * bool(spare)))\n",
      "    try:\n        room = '' if spare is None else ', on the spare disk %.0f GB' % (shutil.disk_usage(spare).free / 1e9)\n    except OSError as e:\n        room = ', THE SPARE DISK DOES NOT ANSWER (%s): what is sealed there is not in this list; REPORT' % type(e).__name__\n    lines.append('free at the run %.0f GB%s' % (shutil.disk_usage(root).free / 1e9, room))\n"))
edit('answer41.py',
     ("    sys.path.insert(0, json", "    sys.dont_write_bytecode = True                       # nothing may be added to the folder of the program\n    sys.path.insert(0, json"),
     ("    need(who == 'owner' or word not in ('stage', 'finish') or shutil.disk_usage(root).free >= 5e9, ", "    need(who == 'owner' or shutil.disk_usage(root).free >= 5e9, "),
     ("It refuses: stage or finish by the session with less than 5 GB free;", "It refuses: any word of the session with less than 5 GB free; words of the owner that hold a no or a second one of the five words;"),
     ("        need(seed in said.decode('utf-8') and word in said.decode('utf-8'), 'the_words_name_neither_seed_nor_word')\n",
      "        text = said.decode('utf-8')\n        need(seed in text and word in text, 'the_words_name_neither_seed_nor_word')\n        need(sum(w in text for w in ('stage', 'finish', 'check', 'accept', 'end')) == 1 and not any(w in text for w in ('不', '别', '先')), 'the_words_can_be_read_otherwise_ask_for_the_plain_sentence')\n"))
print('ok')
