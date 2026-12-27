"""Review candidate for the existing HP07 holder. No entry point or registration.
All modules are supplied by the authenticated, pinned original operator.
The outer process owns the durable lock, plan and custody through final close.
"""
import os
import time


def before_p(limits18,phase,inputs,o,resources,activation,adapter,pc,observer,
             plan,record,assessment):
    """Keep the return values local. No attempt is requested in this function."""
    owner_pid=os.getpid()
    snapshot,margins,spare=limits18.pre_p(
        phase,inputs,o,resources,activation,adapter,pc,plan,record,assessment)
    original=o.wire(snapshot)
    used=False

    def after_p(initial,verified,archive,exchange):
        """Existing operator only after the sole authenticated PC commitment.
        All failures remain under the original external durable lock.
        """
        nonlocal used
        if used or os.getpid()!=owner_pid:
            raise ValueError('HP07 LOCK')
        used=True
        return phase.continue_once(
            inputs,observer,o,activation,adapter,initial,verified,archive,
            exchange,o.decode(original),assessment,time.time_ns)

    return snapshot,margins,spare,after_p
