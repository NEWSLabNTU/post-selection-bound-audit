# Long-path test failure

The first local policy-copy boundary test stopped during gate init before any
network operation. The gate's pending path under this evidence directory was
too long for the active Windows path handling. The incomplete evidence is
preserved. The test evidence root was shortened to
`local_engineering_batch3/KRBR1/BOUNDARY_V1`; no production plan, request,
gate, runner, policy, threshold or data scope changed.
