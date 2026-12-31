"""29Q: use the authenticated CL812 window_id -> group_name object in place.

Use this Development for the existing dev argument to junction_o.worker.
This module neither obtains a source nor generates mappings from provenance.
The prior process lock, file lease, native session and close path are inherited.
"""
import json

from native_dev_p import Development as _Prior, _distinct, _invalid_number, _path
from origin_ready import canon, digest, is_sha, need


def _decode(raw):
    table = json.loads(raw.decode('utf-8'), object_pairs_hook=_distinct,
                       parse_constant=_invalid_number)
    need(type(table) is dict, 'group object')
    return table


def _ordered(table, keys, commitment):
    # The order is the approved evaluation roster, never JSON insertion order.
    need(type(keys) is tuple and len(keys) == 2915 and all(is_sha(k) for k in keys)
         and tuple(sorted(set(keys))) == keys and digest(canon(keys)) == commitment,
         'ordered group source')
    need(table.keys() == set(keys), 'group membership')
    taken, pairs = set(), []
    for key in keys:
        name = table[key]
        # CL812 s08_prepare_241.mapping, lines 73-84: exactly one root member.
        # No stripping, numbering, normalization, path repair, or lookup fallback.
        need(type(name) is str and name and '/' not in name and not name.startswith('.'),
             'invalid group')
        need(len(_path(name)) == 1, 'native root member')
        need(name not in taken, 'repeated group')
        taken.add(name)
        pairs.append((key, name))
    return tuple(pairs)


class Development(_Prior):
    """Same signature as 29P. original supplies only admit(), acquire() and groups()."""

    def groups(self):
        self._claim('groups')
        self._stream._same()
        need(self._stream.rewound and self._stream.tell() == 0, 'verified stream required')
        raw = self._original.groups()
        need(type(raw) is bytes and digest(raw) == self._pin, 'group bytes')
        self._table = _decode(raw)
        self._raw = raw
        self._next = 'resolve'
        return raw

    def resolve_groups(self, raw, keys):
        self._claim('resolve')
        need(raw is self._raw, 'group buffer')
        self._stream._same()
        self._pairs = _ordered(self._table, keys, self._keys)
        self._table = None
        # Port.confirm_group_keys still requires journal.mapping(raw, pairs, keys).
        # No handle is opened here. Only Port.open_reader invokes open_limited.
        self._next = 'open'
        return self._pairs
