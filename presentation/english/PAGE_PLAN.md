# English presentation: style and page regions

## Design and timing

Use the actual supplied course template: white background, burgundy header, original university logo and pale red footer. Retain the 16:9 layout and editable diagrams. Use Arial with a compatible local fallback for rendering. Rewrite slide text concisely in English rather than fitting a literal translation into the Chinese layout. The university logo remains the original bilingual artwork.

The 13 main slides total 460 seconds, with 20 seconds of transition buffer within the eight-minute presentation. Q&A lasts two minutes. Three additional slides support Q&A. Each demo receives 25 seconds of video plus ten seconds of explanation. Names and video files remain placeholders. Each member must introduce themselves at their first speaking turn.

## Page-by-page region plan

All content slides share a section header and university logo at the top, an evidence/source line above the footer, and a page number.

| Page | Topic / time | Main content region | Secondary region | Purpose / boundary |
| --- | --- | --- | --- | --- |
| 1 | Cover / 10 s | Original burgundy title area; English project title | One-line aim, member placeholder, date, original logo | Identify the course project |
| 2 | Motivation / 30 s | Three equal cards: scene questions, obstacle cues, navigation | User-control statement below | Connect user tasks to the three demos |
| 3 | Related Work / 25 s | Three-column comparison: project, design, adopted idea | Source numbers and synthesis below | Explain design influences without borrowing performance claims |
| 4 | Architecture / 45 s | Glasses, phone, computer and cloud in four columns | Connection labels; local alert branch; network caveat | Distinguish local telemetry from remote model processing |
| 5 | Hardware / 40 s | Module / interface / software-use table | Protocol summary below | Link hardware responsibilities to software; distinguish commands from physical verification |
| 6 | Agent / 45 s | Input, intent/session state and tools in three nodes | Three concise example requests and actions | Explain rule routing and bounded context accurately |
| 7 | Demo A / 35 s | Exact 16:9 video slot on left | Ask, follow up, verify on right | Show visual Q&A and the image actually submitted |
| 8 | Sonar / 35 s | Three equal distance and beep-rate cards | Invalid-data behavior and foreground limitation below | Explain deterministic local alerts and their limits |
| 9 | Demo B / 35 s | Exact 16:9 video slot on left | Distance bands, IMU and faults on right | Observe real recorded behavior; retain audio |
| 10 | Navigation / 35 s | Destination, candidates, selection, start across top | In-app route and Amap handoff below | Explain confirmation, stale location and manual return |
| 11 | Demo C / 35 s | Exact 16:9 video slot on left | Search, check, start on right | Demonstrate address verification and route handoff |
| 12 | Experiments / 45 s | Test layer / method / evidence scope table | Future measurement plan below | Separate software checks, protocol tests and historical device evidence |
| 13 | Findings / 45 s | Test-count card left | Implemented flows and evaluation gaps right | Report evidence without treating test count as recognition accuracy |
| 14 | Backup: parameters | Label/value rows | Boundary notes in final row | Support technical questions |
| 15 | Backup: speaking plan | Four-member and three-member allocations | Timing equation and name-introduction rule below | Support rehearsal; allocations remain provisional |
| 16 | References | Numbered projects and repositories left | Source links right; course requirement below | Make provenance traceable |

## Video insertion

Replace `DEMO_A_VIDEO_AREA`, `DEMO_B_VIDEO_AREA`, and `DEMO_C_VIDEO_AREA` on slides 7, 9 and 11. Each slot is exactly 16:9. Remove the placeholder text and play symbol when inserting a video. No video recording is embedded in this delivery.

## Evidence policy

Retain the evidence scope of the approved Chinese deck. The 141 Python tests are software verification, not an accuracy score. Historical device reception does not establish current connectivity. Local telemetry is not relayed to the desktop Agent. Independent Amap navigation requires the user to return to the assistant; background telemetry and motor response remain limitations.
