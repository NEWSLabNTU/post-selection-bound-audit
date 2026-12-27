from pathlib import Path
H = Path(__file__).resolve().parents[1] / 'tools'
def sub(name, pairs):
    p = H / name
    s = p.read_text(encoding='utf-8')
    for a, b in pairs:
        if s.count(a) != 1:
            raise SystemExit('%s: %d times %r' % (name, s.count(a), a[:80]))
        s = s.replace(a, b)
    p.write_bytes(s.encode())
sub('toy_cause.py', [
 ("def dec_forward(self, batch):\n    x = batch['input_dict']['obj_trajs']\n",
  "def swap_top(head, args, out):\n    \"\"\"the same invented fault in the last score head: a few rows get their two highest logits exchanged, some of them moved by more than 1 mm, some not at all\"\"\"\n"
  "    dec = head.dec[0]\n    s = out.view(-1, 64)\n    if s.shape[0] < 2 or not dec.fault or s.dtype != torch.float32:\n        return out\n    s = s.clone()\n"
  "    for j in torch.nonzero(dec.swap).flatten().tolist():\n        a, b = s[j].topk(2).indices.tolist()\n        s[j, a], s[j, b] = s[j, b].clone(), s[j, a].clone()\n    return s.view_as(out)\n\n\n"
  "def dec_forward(self, batch):\n    if not hasattr(self.motion_cls_heads[5], 'dec'):\n        self.motion_cls_heads[5].dec = [self]\n        self.motion_cls_heads[5].register_forward_hook(swap_top)\n    x = batch['input_dict']['obj_trajs']\n"),
 ("    return BASE(self, batch)\n", "    self.swap = ((self.kind == 0) | (self.kind == 2)) & ((x[:, 5, -1, 4].double().abs() * 1000).long() % 16 == 0)\n    return BASE(self, batch)\n"),
 ("                if packing == 'certificate' and meta['window_id'].endswith('0003'):                 # an invented near tie: Top-1 changes, no coordinate moves\n                    p = o['probs'][2]\n                    i, j = np.argsort(-p)[:2]\n                    p[i], p[j] = p[j], p[i]\n                    o['top1'] = o['probs'].argmax(1)\n", ""),
 ("        toy[tag, 'listed'] = f['all64_above_1mm']\n", "        toy[tag, 'listed'], toy[tag, 'changed'] = f['all64_above_1mm'], f['top1_changes']\n"),
])
sub('test_cause.py', [
 ("    check('s07 plain: the near tie is tested as companion and its margin holds', 'MARGIN_RULE 1 of 1' in p and '\"listed\": false' in p and '\"listed_over\": false' in m, p + m)\n",
  "    n = J['s07 changed']\n    check('s07 plain: every changed action is tested, listed ones and near ties, and every margin holds', 'MARGIN_RULE %d of %d' % (n, n) in p and p.count('MARGIN HOLDS') == n == m.count('CHANGED_TOP1')\n"
  "          and '\"listed\": false' in p and '\"listed\": true' in p and '\"listed_over\": false' in m and '\"listed_over\": true' in m and m.count('\"same_top1_64\": true') == n, p + m)\n"),
 ("    check('must fail: %s is refused by %s' % (model, want), rc == 1 and 'FAIL ' + want in j and 'NOT established' in j, log + j)\n",
  "    others = {x for x in ('F1', 'F2', 'F3', 'F4', 'F5') if 'FAIL ' + x in j}\n    check('must fail: %s is refused by %s%s' % (model, want, '' if model == 'weights' else ' and not by F1'), rc == 1 and want in others and (model == 'weights' or 'F1' not in others) and 'NOT established' in j, log + j)\n"),
])
