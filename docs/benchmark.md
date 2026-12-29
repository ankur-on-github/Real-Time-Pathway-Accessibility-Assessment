# M8.3 · 60-second timing results

Windows, Intel Core i7-12650H, OpenCV CPU processing, 5 cm grid, 70 cm width, 10 cm margin per side. No Depth Pro inference. The benchmark excludes the first displayed result. Delay starts when a camera read returns and ends after the display event pump. No camera images were retained.

| Input | Startup | Fresh displays | Per second | Median delay | 95th percentile | Target |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| BisonCam diagnostic 640 × 480 | 2.54 s | 62 | 1.03 | 215 ms | 294 ms | Missed |
| BisonCam diagnostic with recovery 640 × 480 | 4.13 s | 0 | 0 | unavailable | unavailable | Missed |
| Paced synthetic 640 × 500 at 15 fps | 0.32 s | 367 | 6.12 | 232 ms | 278 ms | Met |

The webcam runs used temporary geometry and a private display panel. Both lost alignment to the initial image. The first run latched the pause. The second tried automatic recovery after temporary loss, but could not establish three consecutive matches. Its only display was the warm-up result. The physical cause of the scene changes is unknown. Repeat with the camera fixed on a textured stationary background. The target remains unverified on a fixed calibrated webcam.

In the synthetic run the median queue time was 32.5 ms, alignment 2.3 ms, mapping 99.4 ms, route search 19.0 ms and rendering 23.6 ms. Mapping dominated. The independent medians do not add to total delay. That total also includes UI scheduling and display work.

Repeat with `python live.py --simulate --benchmark` or `python live.py --private --benchmark`. Local timing CSVs stay under results. The target is two fresh assessments per second with p95 below one second over 60 seconds. Latencies apply only to completed displays. Long pauses count against throughput.
