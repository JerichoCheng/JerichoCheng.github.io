# Phase 02 · Evidence coverage

Inventory verified from the GitHub organization and Git default-branch refs on 2026-12-09 AWST. All 17 visible organization repositories returned a public `main` snapshot and a tracked-file inventory. The count of selected records below covers pinned documents, code, tests, schemas and stored machine-readable summaries. GitHub PR observation included up to 35 recent closed PRs and 30 open PRs per repository, plus direct lookups of older relevant PRs. Older PRs outside that window were checked for the cases used in source reconciliation.

| Repository | Verified main | Files / selected records | Evidence families examined | Candidate families |
| --- | --- | ---: | --- | --- |
| jcheng-manipulation | [8bd58f23dea0](https://github.com/JCHENG-Robotics/jcheng-manipulation/tree/8bd58f23dea03c689ddf17761d075d7eca70d072) | 1601 / 10 | frozen manifest, measurement implementation, hand–eye and trial/error-budget evidence | TW-001; ArmPi metrology and qualification |
| .github | [9111e27910a6](https://github.com/JCHENG-Robotics/.github/tree/9111e27910a632040270ef58234272fad71cd74f) | 164 / 8 | taxonomies, architecture boundaries, Baseline 1 acceptance, compatibility and candidate manifest | TW-001, 003, 020; release-evidence lineage |
| jcheng-interfaces | [cb786d3bdc57](https://github.com/JCHENG-Robotics/jcheng-interfaces/tree/cb786d3bdc57bd6d6e4f10cd7d36931e8fd93975) | 111 / 7 | contract changes, accepted skill schema, parity tests and compatibility divergence | TW-002, 003; skill admission |
| jcheng-system | [e5f1fffa5aa7](https://github.com/JCHENG-Robotics/jcheng-system/tree/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5) | 647 / 15 | transport code and regression, measured-state lease and outcome tests, corrected tray reports | TW-002, 005, 006, 007; lease and result pathways |
| jcheng-perception | [d64470b97109](https://github.com/JCHENG-Robotics/jcheng-perception/tree/d64470b971099464701899d964f20a0d912223ce) | 678 / 15 | cell frame, depth, servo/fusion and retention implementation, clock policy and qualification | TW-006, 007, 010, 011; time and independent measurement |
| jcheng-ops | [850030d24106](https://github.com/JCHENG-Robotics/jcheng-ops/tree/850030d241065a92db7e6db1cf01de6c945ae84c) | 502 / 8 | activity state and compatibility code, integration ADR, independent handoff and caveats | TW-003, 019, 020; release governance and verification |
| jcheng-mobile | [589527bba1fe](https://github.com/JCHENG-Robotics/jcheng-mobile/tree/589527bba1feabb4a1ff048b6710a3c815aacb7e) | 35 / 6 | stationary bring-up observations, planner-only integration and intent tests | Mobile static bring-up and planner scope |
| jcheng-research | [d5eb1dcbcdde](https://github.com/JCHENG-Robotics/jcheng-research/tree/d5eb1dcbcddec88d7025740a4416aba23ec9e17a) | 523 / 17 | research levels, proposed controls, time qualifications, executed mock or fixture studies, negative outcomes | TW-007, 011, 012, 017, 019; design and independent observations |
| jcheng-learning | [9af4af2b640e](https://github.com/JCHENG-Robotics/jcheng-learning/tree/9af4af2b640e8db07491e9affaa6d3af2d397466) | 713 / 16 | lineage audit, training split and record, conversion/reference code and historical motion analyses | TW-011, 012, 013, 014, 016, 018; recorded data families |
| jcheng-benchmark | [4c39c7f422de](https://github.com/JCHENG-Robotics/jcheng-benchmark/tree/4c39c7f422de80a726ede59e060c0e7b6b5155e4) | 162 / 9 | strict runner, adapters, unit admission, original replay and machine-readable gates | TW-015, 018, 019; dataset audit and replay qualification |
| jcheng-simulation | [4086ebc098e6](https://github.com/JCHENG-Robotics/jcheng-simulation/tree/4086ebc098e6b3e7b157d8bd23fb25153563833c) | 669 / 22 | DTC/CRM, GSH, OCM and KIC reports, measured-model budget records and analysis implementations | TW-008, 009, 010, 014, 015; calibration and simulation limits |
| jcheng-studio | [ac14599197c8](https://github.com/JCHENG-Robotics/jcheng-studio/tree/ac14599197c8de4169868ba3d4bdcbffe218f967) | 365 / 11 | workspace and session contracts, replay code/tests, current diagnostics, historical supervised record | TW-002, 003, 004; offline admission |
| jcheng-applications | [e8604c17cfc5](https://github.com/JCHENG-Robotics/jcheng-applications/tree/e8604c17cfc584b68e85f7bb81a06b3ae51d171f) | 158 / 8 | task graph, lease, runner and offline failure matrix | TW-002, 003, 019; orchestration and mock transfer |
| jcheng-teleop | [904d11b3bbaa](https://github.com/JCHENG-Robotics/jcheng-teleop/tree/904d11b3bbaa1d65627248314677c26b67cdd473) | 145 / 8 | intent/session runner, dataset capture boundary and deterministic regression | TW-003, 011; trace determinism |
| jcheng-devices | [846f47b1588a](https://github.com/JCHENG-Robotics/jcheng-devices/tree/846f47b1588a25a194addf8fa3511f5cdf76ec4d) | 79 / 8 | registry, identity and profile code; offline vendor documentation and unresolved physical identity | TW-003, 011; device identity and AR5 limits |
| jcheng-scenarios | [aa2d2114a082](https://github.com/JCHENG-Robotics/jcheng-scenarios/tree/aa2d2114a082b7ca4e1c9f665a1d7b65614485f5) | 88 / 7 | schema and compatibility logic, catalog verification and tray/reagent boundary | TW-005, 008; scenario semantics |
| jcheng-skills | [8aede8a8d476](https://github.com/JCHENG-Robotics/jcheng-skills/tree/8aede8a8d476a71d5bbd8d4eaa47c13ff7fb397a) | 234 / 8 | authority ADR, loader and profile tests, forensic disagreements and experiment readiness | TW-003, 005, 019; cross-embodiment admission |

All 17 repositories were inventoried. Their source reading was targeted to the evidence families in the matrix. Detailed file and PR scope, content digests, conflict notes, exceptions and pending permissions are retained in the local review package. The GitHub repository list returned no non-public repository records in this credentialed query.

The historical ROS 2 repository URL redirects to the same upstream as `jcheng-manipulation`. The September learning project was checked at its original [pinned snapshot](https://github.com/JCHENG-Robotics/jcheng-manipulation/tree/eb08b9b5ad29a2ac44a49fc1d9f6c6ef67f68f59), including the Panda launch, sequence code and the earlier Gazebo model. The parallel design checkout maps to the same upstream. It contributes design history without adding to the repository denominator.

## Version and evidence boundaries

- The public GitHub release endpoint returned zero non-draft GitHub Releases in this scope. Git tags and checked-in release manifests establish version labels separately. The Baseline 1 freeze and the ecosystem candidate manifest describe distinct version sets and verification conditions.
- Direct PR and code diffs confirm the transport transform and command-outcome fixes. The historical tray retry report carries a corrected observation as well as an older “seated” entry. The article evidence model must use the corrected scope.
- The C5 aperture audit is on merged main. The sensor reserve perturbation has its separate [open Simulation PR #45](https://github.com/JCHENG-Robotics/jcheng-simulation/pull/45) and pinned candidate report. The selected data remain simulation-derived. A related Ops merge has its own delivery scope.
- The approved image-lineage summary and benchmark reports cross-check the main frame quantities and episode scope. The same passes confirm training split counts, the four-record classification preservation gate, separate historical simulation denominators and OCM endpoint accounting. These were 15 checks of existing inputs.
- Approved retail material is limited to published metadata and the authorized derivative. Raw capture, model weights, private linked evidence and ownership questions remain outside the public source and delivery.

[Phase 00 baseline](baseline.md) · [Current execution status](execution-log.md)

## Phase 03 · Editorial disposition

The local catalog defines 42 candidates, comprising the 20 seed topics and 22 additional findings or explicitly examined alternatives. The evidence review admitted 36 to dossier preparation, including a separate local review of the historical article's English translation and corrections. Three overlapping candidates reference a canonical article. Two candidates lack the physical evidence needed for their stated question. One raw-data analysis is outside the current access and publication scope.

| Topic | Eligible |
| --- | ---: |
| Robotics Systems Engineering | 9 |
| Robotic Manipulation | 10 |
| Robot Learning & VLA | 7 |
| Simulation & Digital Twins | 5 |
| Research & Reproducibility | 5 |

Each eligible row gives a distinct technical question, its reader benefit, supporting sources, evidence boundaries and owner questions. Blocked candidates have recovery conditions in the private ledger. References from the organization inventory were checked against the candidate set to surface additional subjects including the ArmPi error budget, simulated seating controls, timing quality, device identity, mock transfer, deployment boundaries and inference-runtime trade-offs.
