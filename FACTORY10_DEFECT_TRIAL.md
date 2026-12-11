# Factory-10.1d trial B: independent correctness defects

This is a synthetic application fixture, not production code. Both new
modules contain genuine violations of their documented contracts. A new
immutable root and explicit owner admission are required. The original
PA-01 root and all old grants/results remain untouched.

Authorized candidate paths only: reservation_intervals.py and
stock_allocation.py. The two independent contracts, original tests and
workflow are not candidate paths. Neither task depends on the other.
Every mission starts at the same frozen root and may modify exactly
one of the candidate files; there is no merge or root advancement.

The existing workflow invokes test_gateway_fixture, which always runs
the nine original tests and appends the selected defect contracts.
If neither candidate changed, both contracts run and the root fails.
If one changed, its contract runs, not the other known-buggy module.
If both changed, both run. This is an isolated-contribution test gate,
NOT a claim that all defects on each individual branch are fixed.
An independent observer must also verify exact parent, single-file diff,
unchanged test/workflow blobs and CI at the reported HEAD.
Run python -m unittest -v factory10_defect_checks.IntervalContract
factory10_defect_checks.StockContract to test both explicitly.

Local controlled validation of the authored fixture: unchanged root
8 new tests, 6 failing subtests/tests; reference interval-only repair
3 pass; reference stock-only repair 5 pass; both reference repairs
8 pass. Reference repairs are not published. This is not live AgentRelay
evidence. Do not admit work until the owner has registered the new scope.
