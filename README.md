# Model-driven conformance testing of Tor circuit establishment — replication repository

This repository contains only the material of the study
*"Model-Driven Conformance Testing of Security-Relevant Circuit-Establishment Behavior in Tor: An FSM-Based Case Study"*
(N. Denli Bayır, N. Yılmaz, B. Berkcan), published in *Applied Sciences* **2026**, *16*(24), 12530,
https://doi.org/10.3390/app162412530. The frozen replication package (v2.1, matching the published paper) is deposited on
Zenodo: https://doi.org/10.5281/zenodo.24746620.

## How to cite
If you use this material, please cite the paper:

> Denli Bayır, N.; Yılmaz, N.; Berkcan, B. Model-Driven Conformance Testing of Security-Relevant Circuit-Establishment
> Behavior in Tor: An FSM-Based Case Study. *Appl. Sci.* **2026**, *16*, 12530. https://doi.org/10.3390/app162412530

```bibtex
@article{DenliBayir2026TorFSM,
  author  = {Denli Bay{\i}r, Nurcan and Y{\i}lmaz, Nebi and Berkcan, Bekir},
  title   = {Model-Driven Conformance Testing of Security-Relevant Circuit-Establishment Behavior in Tor: An FSM-Based Case Study},
  journal = {Applied Sciences},
  year    = {2026},
  volume  = {16},
  number  = {24},
  pages   = {12530},
  doi     = {10.3390/app162412530}
}
```
and, for the code and data, the replication package: https://doi.org/10.5281/zenodo.24746620.

| Path | Content |
|---|---|
| `server/fsm.ts` | Abstract FSM (10 states, 13 events, 25 valid transitions) and the preliminary classification function |
| `experiments/baselines.mjs` | Original Random Testing, GreedySC and MDT implementations (TypeScript/JS) |
| `analysis/torfsm.py` | Mulberry32-exact Python port of the model and strategies, plus reset rules, W/Wp/UIO suites, single-fault mutants and the triage rules (`triage()`) |
| `analysis/*.py` | Scripts that regenerate every model-level number and figure of the paper (see below) |
| `analysis/out/` | Their outputs: `model_results.csv`, `budget_curves.csv`, `triage_105.csv`, `fidelity.json`, `summary.json` |
| `figures/` | Figures 1, 3, 5, 6, 7 of the revised paper |
| `replication/` | Tor patches, AFL/AFLNet harnesses, run scripts, first-round mutation script, and the retained Chutney run evidence |

## Reproducing the model-level results
Python ≥ 3.10 with `numpy` and `matplotlib`:
```
cd analysis
python3 verify.py     # reproduces Table 9 and the earlier 100-seed budget experiment (checks the port against baselines.mjs)
python3 check_mut.py  # reproduces the first-round mutation scores; checks the fast kill counter
python3 run_all.py    # all strategies x budgets x reset rules, triage of the 105 undefined pairs
python3 curves.py     # budget curves (Fig. 7) and complete-suite lengths
python3 fidelity.py   # ordering properties, abstraction vs hop-explicit refinement (Table B2)
python3 exact_counts.py # exact event counts for a complete kill, per-seed bisection (Table 11)
python3 figures.py    # figures/Fig3, Fig5, Fig6, Fig7
```
Seeds: 1000–1029 (main configuration, curves, mutants, Table 11); 1000–1099 (earlier budget sensitivity experiment).

## Implementation-level evidence
`replication/evidence/rerun_202612_bundle.tgz` holds the repeated paired runs (Dec 2026) on Tor 0.4.6.10 and 0.4.9.14 that
the paper reports, with the corrected harness `run_replay_fixed.sh` and the first-series harness `run_replay_orig.sh`.
Defect fixed: Chutney's torrc sets RunAsDaemon 1, so the first harness stopped only the parent process and the instrumented
client of an experimental run could still be running when the next benign run started (one marker and one invariant in the
first-series benign run on 0.4.9.14, seed 2718). The corrected harness stops the previous client before the log snapshots,
runs the client in the foreground, stops it via its PID file, and refuses a benign run while a Tor process carries
TOR_FSM_ATTACK_REPLAY (`guard.log`). Repeated runs: benign 0/0/0 on both releases; experimental 58/59/56 (0.4.6.10) and
734/703/703 (0.4.9.14) invariant occurrences for seeds 42/137/2718.

The other bundles in `replication/evidence/` hold the first-series Chutney run directories for Tor 0.4.6.10 and 0.4.9.14
(benign/experimental, per-node `relay_counts.csv`, `metrics.csv`, `RESULTS.md`, `tor_version.txt`).
Directory names contain "replay" from an earlier wording; the check is a duplicated-EXTEND2 misbehaving-client check.
Larger raw Shadow/Chutney logs of earlier development stages are attached to the release `replication-data-v1`;
Shadow results are not used in the paper.

## Note on earlier repository content
Earlier development material (web dashboard, thesis and proposal build files, unrelated course material, pasted logs
and AI-agent working notes) has been removed from `main` to keep the repository limited to the study; it remains in
the git history (last commit before the clean-up: `b851c27`). No result of the paper comes from the excluded `feature/attack-scenarios` branch.

Checksums of all files: `SHA256SUMS`.
