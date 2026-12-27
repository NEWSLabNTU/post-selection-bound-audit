"""Test input for test_set_r1.sh: a manifest of 5,858 windows with one action each (the space gate reads only n_actions)."""
import json, sys
json.dump({"windows": [{"n_actions": 1}] * 5858}, open(sys.argv[1], "w"))
