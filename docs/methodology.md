# Proposed methodology

## Measurement model

Fix the camera above a short, level section with both ends in view. Measure four ground points spanning the region, with no three collinear. Pair their image coordinates with ground coordinates in centimetres. Estimate a planar homography and check the scale against independent measured distances. Recalibrate after camera movement.

Warp the empty reference and subsequent frames onto the same overhead canvas. Choose a documented scale in centimetres per cell. Rows run from entrance to exit and columns from left to right. Store grid coordinates as (row, column) and convert to (x, y) for drawing.

## Ground occupancy and gaps

Compare aligned frames with the empty reference. Test thresholding and morphological filtering under changing light. A ground-plane transform distorts objects above the surface. Estimate ground contact where visible and mark ambiguous or occluded ground as unknown. Keep the pathway boundary separate from the visibility mask.

Measure contiguous runs of free cells across each row. Multiply each run length by the grid scale to obtain its width. For the baseline, sum all free widths per row and take the smallest row total across the segment. Compare that value with the requested width.

## Continuous passage

The route demo implements this model for rectangular test layouts. The search considers centres at cell corners, edge midpoints and cell centres. It measures distance to the nearest blocked square or side boundary using a Euclidean distance transform. The entrance and exit are open across the full width. The largest feasible diameter is found by binary search over the available diameters. Equality counts as a fit. A coarse grid can miss a path that would work with finer sampling. The width reported for uncertain layouts counts only observed free ground.

Model a moving object as a disc of diameter equal to the requested clearance. For each candidate centre, measure distance to the closest blocked footprint or lateral boundary. Treat entry and exit as open gates. Account for cell size when converting distances to usable margins.

1. Keep centres with at least half the requested width available in every direction. Exclude unknown cells from the usable footprint.
2. Start a four-neighbour breadth-first search from all eligible entrance cells. Recover a path using parent pointers if any exit cell is reached.
3. If the search fails, repeat with unknown ground provisionally free. A connection only in this optimistic case means **uncertain**. Failure in both cases means **blocked** under the model.
4. Search over candidate widths to the chosen grid precision. Feasibility can only decrease as the width increases. On the widest confirmed route, mark the point of minimum clearance and report twice that radius. Flag visibility limits on the estimate.

## Evaluation plan

Stage edge, central and staggered obstacles, including pairs with equal total free width. Record tape measurements of the layout and independently check whether a test footprint can pass. Include partially hidden ground and changing obstacle positions.

Compare estimated widths with measured references using mean absolute error in centimetres. For each method, report false clear decisions among known blocked trials, along with trial counts. Report uncertain cases separately and measure end-to-end frames per second with hardware and resolution recorded. See the [development simulations](development/comparison.md) for preliminary results and the [Review-1 methodology](research-gap.md) for the planned three-way comparison. Physical validation remains pending.
