# Phase 01 · Reference sites and Writing design

References were read on 2026-12-09 AWST. Observations describe their visible organization and influence on this Writing surface.

| Reference | Observed feature | Application |
| --- | --- | --- |
| Julia Evans | The blog exposes recent posts and a category-organized index. The SQLite note combines small reproducible examples with specific limits of the author's testing. | Keep topic and recent entry paths. In a failure case, place the diagnostic and its limits beside the trace or example. [Blog](https://jvns.ca/), [SQLite note](https://jvns.ca/blog/2026/07/17/learning-about-running-sqlite/) |
| Bartosz Ciechanowski | The Moon explainer progresses from an initial visual observation to sections that change the coordinate perspective and model complexity. | Place each diagram at the question it resolves. For a transform article, establish the frames before showing a measured or modeled trace. [Moon](https://ciechanow.ski/moon/) |
| Josh W. Comeau | The anchor-positioning tutorial exposes a contents list, first and latest dates, and small demonstrations in the relevant section. | Give long articles native jump links, exact section IDs and dated corrections. Put a concise worked example where the reader needs it. [Tutorial](https://www.joshwcomeau.com/css/anchor-positioning/) |
| Andrej Karpathy | Featured writing is a bounded list of enduring articles, separate from projects, chronology and publications. | Select representative reading by editorial value and approved scope. Preserve a complete chronological list and keep project material reachable via contextual links. [Featured writing](https://karpathy.ai/) |
| Tony Z. Zhao | Selected research places citation, venue or report classification, project page and available code or tutorial beside each item. The archived profile labels its own status. | A source block should expose the exact document type, snapshot and meaningful companion links. Keep candidate and merged status visible in the evidence ledger. [Selected research](https://tonyzhaozh.github.io/) |
| Fabrizio Musacchio | The blog offers topical browsing, search, RSS, numbered navigation and a simple view alongside summaries. | Keep native topic, archive and RSS links usable without search or scripts. Maintain direct routes to individual pages and pagination. [Blog](https://www.fabriziomusacchio.com/blog/) |
| Mobile ALOHA | The paper, code, datasets and tutorial have direct links. The page distinguishes autonomous skills, teleoperation, robustness and failures. | Mode-label real media at the point of use. Link the method and owning result separately and retain failure examples under their actual scope. [Project evidence](https://mobile-aloha.github.io/) |

## Design direction

Academic Editorial remains the authority. Use existing light paper, dark ink surfaces, teal anchor and focus accents, Georgia/CJK serif headings, system sans body and small monospace values. Use the existing gutter, page edge and prose width. The visual emphasis should come from a real article question, where useful accompanied by a scoped measured figure or comparison.

On wide layouts, the Writing introduction and utilities remain in the left part of the editorial spread. The reading entry and browse sections flow beside them. On narrow layouts the same source order becomes a single column. Make the five topic names stable reader choices, with tags discoverable by their own label. Populate featured articles, navigation between series entries and connected reading from visible approved pages. The Writing index should still be coherent if the original Chinese article is the only item available.

Articles use the existing prose measure, ordinary anchors and source panels. A long article starts with a compact contents list. Use a labelled, keyboard-scrollable table wrapper for wide data; long code and math may scroll within their own container. Keep focus visible when following a heading, translating or scrolling. Prefer an ordinary TOC in the mobile flow and introduce desktop position persistence only if keyboard and viewport checks support it.

The reading paths to test are researcher → topic → method → pinned report, engineer → focused failure case → implementation, and student → featured article → terminology or related reading. Check keyboard-only traversal and no-JavaScript basics alongside the six-width render matrix.
