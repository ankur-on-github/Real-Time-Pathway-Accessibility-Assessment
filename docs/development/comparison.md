# Development simulations · 10 scenes

| Group | Method | False clear | False block | Uncertain | Unassessable | Definite |
| --- | --- | --- | --- | --- | --- | --- |
| All | summed | 2/3 (66.7%) | 0/7 (0.0%) | 3/10 (30.0%) | 0/10 (0.0%) | 7/10 (70.0%) |
| All | connected | 0/3 (0.0%) | 0/7 (0.0%) | 5/10 (50.0%) | 0/10 (0.0%) | 5/10 (50.0%) |
| clear | summed | unavailable | 0/1 (0.0%) | 0/1 (0.0%) | 0/1 (0.0%) | 1/1 (100.0%) |
| clear | connected | unavailable | 0/1 (0.0%) | 0/1 (0.0%) | 0/1 (0.0%) | 1/1 (100.0%) |
| edge | summed | unavailable | 0/1 (0.0%) | 0/1 (0.0%) | 0/1 (0.0%) | 1/1 (100.0%) |
| edge | connected | unavailable | 0/1 (0.0%) | 0/1 (0.0%) | 0/1 (0.0%) | 1/1 (100.0%) |
| hidden | summed | unavailable | 0/2 (0.0%) | 0/2 (0.0%) | 0/2 (0.0%) | 2/2 (100.0%) |
| hidden | connected | unavailable | 0/2 (0.0%) | 2/2 (100.0%) | 0/2 (0.0%) | 0/2 (0.0%) |
| limit | summed | 0/1 (0.0%) | 0/2 (0.0%) | 3/3 (100.0%) | 0/3 (0.0%) | 0/3 (0.0%) |
| limit | connected | 0/1 (0.0%) | 0/2 (0.0%) | 3/3 (100.0%) | 0/3 (0.0%) | 0/3 (0.0%) |
| split | summed | 1/1 (100.0%) | unavailable | 0/1 (0.0%) | 0/1 (0.0%) | 1/1 (100.0%) |
| split | connected | 0/1 (0.0%) | unavailable | 0/1 (0.0%) | 0/1 (0.0%) | 1/1 (100.0%) |
| staggered | summed | 1/1 (100.0%) | 0/1 (0.0%) | 0/2 (0.0%) | 0/2 (0.0%) | 2/2 (100.0%) |
| staggered | connected | 0/1 (0.0%) | 0/1 (0.0%) | 0/2 (0.0%) | 0/2 (0.0%) | 2/2 (100.0%) |

Matched openings 6 · Missed openings 0

Mean absolute opening error 0.00 cm.

![Signed errors](errors.svg)

## Disagreements

- Centre box · Reference blocked, sum passable, connected blocked (insufficient_width).
- Hidden patch · Reference passable, sum passable, connected uncertain (hidden_ground).
- Shadow · Reference passable, sum passable, connected uncertain (hidden_ground).
- Stagger 40 · Reference blocked, sum passable, connected blocked (insufficient_width).

## Interpretation

![Edge and centre maps](pair.png)

The centre box splits the opening into two gaps. The close stagger leaves too little space for the turn. Adding disconnected widths misses both failures. The hidden patch and shadow cover an empty simulated floor. The connected check withholds a route in both, reducing coverage. Both methods abstain on all three near-limit scenes.

The six matched openings use ideal, grid-aligned sections 100 cm from entry. This checks the section measurement separately from route width. Zero error on these fixtures does not establish physical accuracy. The hidden and staggered cases have no matched section. These are development cases only.
