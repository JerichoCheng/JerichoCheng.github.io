# Design specification

The site introduces Jericho Cheng and lets readers inspect the engineering evidence. The flagship is one project inside the personal site. The voice follows the original debugging retrospective: name the system, say what ran, and show the limitation next to the result.

## Two low-fidelity directions

| | A · Academic editorial | B · Engineering portfolio |
| --- | --- | --- |
| Desktop | Nav / name, field and evidence links alongside a printed figure / two ruled selected works / architecture excerpt / questions and writing | Nav / full-width system diagram / matrix of project tiles / person and CV / writing |
| Mobile | Name, field, links, figure, selected work; a native menu disclosure | System graphic followed by scrolling tile stack and late identity |
| Supervisor | Identity and research quick to find | System dominates the first impression |
| Hiring | Role and validation visible in project rows | Tile hierarchy is quick to scan, but context is easily lost |
| Peer | The diagram invites inspection after establishing the question | Graph is immediately visible but can suggest a runtime console |

Use A for hierarchy and B for the figures and case structure. The opening figure is the simulated pick-and-place sequence, not a photograph or result trace. The ecosystem uses static HTML flows with source links and separate readouts for authority and evaluation. Description and source travel with each technical claim.

## System

The reading surface is warm paper `#f6f4ee`, ink `#202a29`, and petrol blue `#1d5b68`. The dark surface uses `#161e20`, `#edf1eb` and `#a7dce0`. The drawing sheet uses a darker blue in both themes. Serif display, system sans body and system mono identifiers are local fonts. A 4 px base grid, ruled edges, sparse borders and 4 px control corners carry across both languages. Content maxes out at 1120 px and prose around 72 characters. The home and architecture use wider measures. At 960 px the primary navigation becomes a native disclosure. At 720 px split compositions reflow into one column. Code scrolls within its own box if needed.

Text links underline in prose, and important actions are at least 44 px high. Keyboard focus is a visible outline. The header keeps native disclosure semantics without JavaScript and Escape closes it with JavaScript. Theme settings are System, Light and Dark. Disclosure, theme, search and language have explicit accessible labels. A page with no translation uses the other language's writing index, visibly labelled. Source links are ordinary links. There are no timed or scroll-triggered reveals.

## Sitewide desktop refinement

At 1024 CSS px the site uses a shared desktop content edge, with a maximum width of 1,440 px. The project index keeps its overview rows. Page headings, contextual tools, project facts and body material use separate rails where the content benefits from a side-by-side reading path. Articles keep a comfortable prose measure and a desktop table of contents. Narrow pages stack in their existing reading order. Both homepages place the owner-provided portrait beside the name within the existing opening, while the manipulation schematic is shown in its project case.
