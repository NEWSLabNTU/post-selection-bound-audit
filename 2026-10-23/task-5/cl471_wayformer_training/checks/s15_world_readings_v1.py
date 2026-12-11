"""CL539 section 1: the corrected stand-in's readings, to be set beside 142's (records/s13_command_facts_142_1.txt).
Runs the same read-only facts script that ran on 142, in the corrected world.  Prints; judges nothing; runs no package script."""
import s14_world_lib_v3 as w

w.fresh()
rc, lines = w.send('checks/s13_command_facts_142_v1.sh')
for line in lines:
    print(line)
print('WORLD_READINGS rc=%d' % rc)
w.end_all()
