---
id: tw-022
translationKey: tw-022
article_type: experiment-report
topics:
- manipulation
slug: world-x-feedback-tray-seating
claim_ids:
- G21-GSH-01
- TW-022.c02
- TW-022.c03
evidence_modes:
- simulation
related_article_ids:
- tw-008
- tw-009
- tw-024
draft: false
title: How One Orientation Feedback Term Changed Simulated Tray Seating
summary: With grasp, geometry, and seat checks held fixed, a paired simulation adds
  one world-X orientation term at seating. It improves one edge group while leaving
  small margins that matter to interpretation.
locale: en
layout: writing
TocOpen: true
tags:
- Robotic manipulation
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- contact-aware-manipulation
series:
- contact-and-seating
series_order: 5
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-022
publication_status: approved
author: Jericho Cheng
---
## Why a small orientation change can matter during descent {#question}

A tray can reach the pocket while still being unable to seat. One side can touch the rim first and leave the other side blocked. The later GSH simulation tested one intervention by adding world-X orientation feedback to an existing lateral and world-Y orientation controller. The control and treatment share the carry and approach. The added term acts only after the rim-free pre-insertion approach settles.

“Orientation feedback” could suggest that the controller corrects all attitude components throughout the move. Here the intervention is limited to one component relative to the tool orientation at the end of pre-insertion. This reference isolates the modification without forcing the tool to track an ideal global attitude throughout the operation.

## Match the conditions before comparing outcomes {#protocol}

The comparison used the frozen PiPER X MuJoCo model, with a 129 × 87 mm pocket opening and a depth of 4.89 mm. Both controllers use the same grasp, a −0.05 mm fixture translation on world X, and a −0.075 mm world-X reference compensation. Both recheck the carry before descending. The second observation condition injects a one-time +0.010 mm error into the C4 arrival estimate used to initialize descent. It is a prescribed input challenge. It does not model an entire imaging and recognition error process.

A seat requires floor contact, depth error within 0.8 mm, and lateral error within 0.40 mm. A 500 ms verification hold precedes release, with another check after retreat. Alongside the binary outcome the study reports a lateral margin:

$$
m=0.40\ \mathrm{mm}-\max(e_{before\ release},e_{after\ retreat}).
$$

Each $e$ is the nonnegative lateral error in the respective phase. A positive $m$ indicates remaining lateral slack and leaves the floor-contact and depth criteria in force.

## The change helps a particular group {#results}

| Paired group | Injected bias | Baseline | Added world-X feedback | Lowest treated lateral margin |
| --- | ---: | ---: | ---: | ---: |
| Negative grasp X near the failing Y band | 0 mm | 18/24 | 24/24 | 0.01663 mm |
| Negative grasp X near the failing Y band | +0.010 mm | 14/24 | 24/24 | 0.01282 mm |
| Central grasp X | 0 mm | 12/12 | 12/12 | 0.15665 mm |
| Central grasp X | +0.010 mm | 12/12 | 12/12 | 0.15054 mm |
| Positive grasp X | 0 mm | 12/12 | 12/12 | 0.33130 mm |
| Positive grasp X | +0.010 mm | 12/12 | 12/12 | 0.34025 mm |

The negative-edge rows locate the improvement. The central and positive groups already passed every condition, yet six of their matched pairs lost margin with feedback. The largest reduction was 0.00450 mm. A binary pass count would hide those cases. The lowest treated margin in the challenged negative-edge group was just 0.01282 mm, so its complete count cannot be read as wide tolerance.

## Scope of the decision {#limits}

Each cell reports a fixed set of simulator scenarios. The bias conditions reuse scenarios from the design, so adding the cells would not yield independent physical reliability trials. The result depends on the chosen geometry, contact model, grasp, and controller. Compliance, calibration, and sensor uncertainty on a real robot remain untested by this comparison. The mainline report documents a representative integration replay of selected scenarios. This article audits the existing results and did not rerun the model.

## Sources and verification {#sources}

Prepared from the engineering and offline records above, with Codex assistance for writing and numerical cross-checks. Individual design or operation is attributed only where the cited records identify a contributor.

- [GSH paired seating study and model acceptance rules](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/GSH-C5-SEATING-REVIEW.md#L7-L39)
- [Negative-edge held-out study artifact](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/evidence/20261208_gsh_c5_roll_review/negative-edge.json)
- [Central and positive study artifact](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/evidence/20261208_gsh_c5_roll_review/central-and-positive.json)
- [Merged orientation feedback evaluation](https://github.com/JCHENG-Robotics/jcheng-simulation/pull/43)
