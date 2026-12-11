"""Synthetic only. The second check has an independent reference."""
def production(x):
    doubled = 2 * x
    return doubled + 1

def identity_check():
    return production(3) == production(3)

def reference_check():
    return production(3) == 7

