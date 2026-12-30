"""Independent side of the existing review/contrast operation, in memory.

Only the issuer owns the role, authenticated roster, latest F receipt per seed,
separately checked rows and registered draws. Use those same buffers in-domain.
Never supply a worker summary, worker receipts or a second read. This function
produces only the expected comparison fields. It cannot issue a ticket, grant
access, populate authority/context or acknowledge a phase.
"""


def expected(post, witness, *, role, roster, rows, receipts, draws):
    """Map post27/remaining checked rows to peer28's exact comparison shape.

    receipts is the independent seed -> latest F source digest mapping.
    The two controls both use pre06. Only the joint phase carries donor bits.
    Keep the caller's seed order, including when checking its source binding.
    """
    post.need(role in ("planted", "blank", "formal"), "role")
    joint = role == "formal"
    seeds = post.SEEDS if joint else post.SEEDS[:1]
    post.need(len(rows) == len(seeds) and set(receipts) == set(seeds), "roster")
    f, own, layer, cuts, groups = post.partition(roster)
    axis = witness.Partition(roster.ids, f, own, layer, groups["near_stationary"],
                             tuple(c[6] for c in cuts))
    arms = post.ARMS if joint else (post.C, post.G, post.S, post.N)
    parts = []
    for seed, (_, on, totals, acted) in zip(seeds, rows):
        post.need(acted["seed"] == seed and acted["index"] == roster.index
                  and post.pin(receipts[seed]) and acted["source"] == receipts[seed]
                  and acted["gate"]["pass"] is True, "identity")
        post.need(acted["order_sha256"] == roster.order_sha256, "unit-order")
        # Re-derive increments from the admitted totals. Keep acted zero-gain
        # windows. Choices were checked upstream and are not comparison fields.
        narrow = {key: totals[key] for key in ("baseline", *arms)}
        parts.append(witness.Record(seed, roster.ids, narrow, on))
    post.matrix_proof(draws, len(roster.ids))
    return witness.reduce_selected(axis, parts, draws)
