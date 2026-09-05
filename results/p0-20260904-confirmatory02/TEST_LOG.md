# P0 test log

- Command: `python3 -m unittest discover -s experiments/p0_representation/tests -v`
- Working directory: project root
- Python: 3.10.19
- Result: 26 tests passed, 0 failed, 0 errors
- Observed wall-clock: 17.009 s for the post-fairness-fix run
- Exit status: 0

Coverage added during finalization:

- strong and multi-axis `SL(3,Z)` basis changes;
- non-diagonal determinant-2/3 supercells;
- explicit periodic-enumeration resource failure;
- exact equality of unsigned multibody and absolute-valued signed signatures;
- `P0 GO / DOWNGRADE / NO-GO` verdict regression.

The authoritative experiment result remains `metrics.json`; this file records the separate unit/regression test command.
