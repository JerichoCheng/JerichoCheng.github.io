---
id: cpu-scheduling-lab
locale: en
title: CPU Scheduling Lab
description: Can a 200 Hz control loop miss fewer deadlines without slowing down a vision workload?
summary: I built a C11 scheduler simulator and a Linux probe, compared three setups on one laptop and traced individual delays in an offline viewer.
role: Creator and developer · simulation, Linux measurements and trace analysis
problem: Can a control loop share a core with a vision worker and still meet its deadlines?
approach: I measured three setups on Linux and replayed each recorded workload under six scheduling policies.
result: Delaying vision by 1 ms reduced missed control deadlines from 490 to 46 per 2,400 cycles.
period: December 2026
status: offline-validated
validation_modes: [offline, simulation]
evidence_modes: [implementation, offline, simulation]
evidence_level: offline replay
featured: false
weight: 12
last_verified: '2026-12-15'
claim_ids: [CPU-20261214-TIMING]
public_evidence:
- title: Results and reproduction steps
  url: https://github.com/JerichoCheng/cpu-scheduling-lab/blob/09e2d8760bc716c7abc07d3cb21a4aedb391533a/README.md
  kind: result
  pinned_ref: 09e2d8760bc716c7abc07d3cb21a4aedb391533a
  scope: Linux measurements for all three configurations and instructions for rebuilding the report.
- title: Protocol and timestamp definitions
  url: https://github.com/JerichoCheng/cpu-scheduling-lab/blob/09e2d8760bc716c7abc07d3cb21a4aedb391533a/docs/experiment.md
  kind: method
  pinned_ref: 09e2d8760bc716c7abc07d3cb21a4aedb391533a
  scope: Thread workloads, instrumentation, a single-cycle trace and model assumptions.
- title: Sample manifest
  url: https://github.com/JerichoCheng/cpu-scheduling-lab/blob/09e2d8760bc716c7abc07d3cb21a4aedb391533a/docs/sample/linux/manifest.json
  kind: data
  pinned_ref: 09e2d8760bc716c7abc07d3cb21a4aedb391533a
  scope: Capture settings, run order and sample digests.
limitations:
- Synthetic workers on one Linux laptop
related: [/projects/offline-replay, /cv]
---
## Experiment design {#method}

I wrote three Linux threads to simulate control, vision and recording. Control runs every 5 ms and has 1 ms from its scheduled release to finish. Vision runs every 20 ms. The recording worker computes and writes to disk every 10 ms.

I kept the same two physical cores throughout. First, control and vision shared a core. Then I shifted every vision release and deadline by 1 ms. Finally, I gave control its own core and moved vision alongside recording. I ran all six possible orders of the three setups, with two seconds per setup in each block.

## What happened on one laptop {#results}

The table counts jobs that finished after their deadlines on Linux. Each denominator covers all six blocks for that worker and setup.

{{< evidence-table "Missed deadlines by worker and placement" >}}

| Placement | Control | Vision | Recording |
| --- | ---: | ---: | ---: |
| Control and vision share a core | 490 / 2,400 | 7 / 600 | 3 / 1,200 |
| Vision delayed by 1 ms | 46 / 2,400 | 6 / 600 | 2 / 1,200 |
| Dedicated control core | 20 / 2,400 | 600 / 600 | 52 / 1,200 |

{{< /evidence-table >}}

On the shared core, 469 of the 490 late control cycles were scheduled to start at the same time as vision. Staggering the two reduced control misses in every block while vision throughput held at 50 jobs per second.

Dedicating a core to control cut its misses to 20, but every vision job ran late. Vision needed 66% of a core on average and recording needed 35%. Together they exceeded one core’s capacity even before file I/O.

## Tracing a late cycle {#trace}

I built a Linux probe and a discrete-event simulator in C11, then wrote an offline trace viewer. In block 4 on the shared core, control job 336 took 10.509 ms from release to completion. Of that, 10.200 ms elapsed before the first application timestamp. The job itself consumed only 0.301 ms of thread CPU time.

Run `make demo` in the [project repository](https://github.com/JerichoCheng/cpu-scheduling-lab/blob/09e2d8760bc716c7abc07d3cb21a4aedb391533a/README.md), open `results/demo/index.html` and select block 4 and **Worst cycle** to inspect that job. The viewer also lets you replay the same workload under six scheduling policies.

## Limitations {#limitations}

These measurements cover synthetic workers on one laptop. Application timestamps alone cannot separate timer wakeup delay from time spent waiting in the run queue. The replay model simplifies I/O waits and ordering within each worker. Measuring a robot’s control latency would require a separate experiment.
