# Development milestones

| Stage | Work | Completion check |
| --- | --- | --- |
| 1. Shared conventions | Agree on grid scale, axis directions, entrance, exit and unknown cells. | Both members can interpret the same hand-drawn grid and clearance. |
| 2A. Camera geometry | Capture an empty scene, measure four points and create a scaled view. | Check independent distances in the warped view against tape measurements. |
| 2B. Route logic | Build synthetic grids and compare separate gaps, summed widths and connected routes. | Tests distinguish one 120 cm gap from two 60 cm gaps at 90 cm clearance and cover staggered obstacles. |
| 3. Integration | Convert obstacle and visibility masks into the shared grid. | A recorded scene produces a route, blocked decision or uncertain status with an inspectable overlay. |
| 4. Live assessment | Add adjustable clearance, widest route search and bottleneck display. | Moving an obstacle updates the assessment and hidden ground triggers an uncertainty check. |
| 5. Evaluation | Repeat measured trials and compare the baseline with route search. | Report width error, false clear decisions, uncertainty counts, processing speed and limitations. |

Stages 2A and 2B can proceed in parallel. Both members should review the first integrated example before collecting evaluation data.
