"""Private side only. No CLI, keys, endpoint, local signer or acceptance default.
The service must independently authenticate the reviewed exec chain and packet source.
Pre-armed channel identity is the challenge binding. Fixed payload carries no identifiers.
"""
EVENT=b'ARCHIVE_COMPLETE'
def require(ok):
    if not ok:raise ValueError('hold')

def receive(service,ticket,channel):
    # The receiving endpoint belongs to the independent collector before any spawn.
    reservation=service.authenticate_reservation(ticket)
    require(reservation.domain=='WF241_B' and reservation.challenge_fresh)
    require(service.unique_channel(reservation,channel))
    # The receiver verifies the sender at send time, not SO_PEERCRED on a socketpair.
    # Reject truncation, attached rights, missing attribution, second packet, missing EOF.
    packet,peer=service.exactly_one_with_kernel_identity(channel)
    require(packet==EVENT and peer.no_other_messages and peer.eof_verified)
    require(service.match_actual_process(peer,reservation,require_exec_chain=True,
                                         require_birth=True,require_code_manifest=True))
    # Must bind challenge, role, order digest, system, launch, start and channel.
    # Commit first, externally anchor the non-rewindable head, then sign. No reissue.
    item=service.reserve_event_once(reservation,'ATTESTED_BY_PROGRAM')
    proof=service.commit_sync_checkpoint(item)
    require(service.verify_checkpoint(proof,item))
    return service.sign_private_ack(proof)

def reconcile(trust,attempt):
    # This decision is internal. Never a launch token.
    d=trust.verified_dossier(attempt)
    if d.public_success or d.possible_public_commit:
        if d.public_success:trust.latch_first_irreversibly(attempt,d.public_identity)
        if not d.public_success:return 'UNKNOWN_HOLD'
        if not (d.original_wait_zero and d.independent_durable_ack and d.single_sender
                and d.same_binding and d.outer_complete and d.journal_reconciled
                and d.independent_review and d.no_conflict):
            return 'FIRST_LOCKED_HOLD'
        return 'FIRST_LOCKED_REVIEW_ONLY'
    return 'O4_REVIEW_HOLD'
