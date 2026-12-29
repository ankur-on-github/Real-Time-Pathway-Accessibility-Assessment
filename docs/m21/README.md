# Classroom review

Run `python main.py walkthrough --review` for a 53-second silent backup video. The desktop walkthrough button uses this extended version. The shorter 35-second command still works without the flag. Both are synthetic camera demonstrations with reference timing. The research cards in the extended video use published results.

## Demonstration order

1. Start **Moving obstacle** in [the launcher](../m20/README.md). With a 70 cm chair and 10 cm margin on each side the requirement is 90 cm. Show how the connected route disappears as the box crosses the centre. Point out the bottleneck and uncertainty.
2. Press Q and select **Audit history**. Explain that signatures authenticate decisions and integrity checks protect the input files. If a paired Android display is available, show the [withdrawal check](../android.md#android-wi-fi-test).
3. Show the [outdoor comparison](../m17/README.md). The 143 test frames came from four videos. Explain why 20 missed clear frames and the poor scene-transfer score keep the classifier offline.
4. Show the [performance results](../m18/README.md). Distinguish the simulated laptop timing from a physical wheelchair test. The [field protocol](../field-check.md) remains pending.

This is a software demonstration. The personal Review-1 recording, measured validation and course-specific submission steps remain separate.

## Software release check

The classroom candidate uses revision `e624021`. All 167 tests passed in the full environment. A local ZIP was assembled from the tracked revision plus the synthetic walkthrough. Its public project credits remain in the source. No local pairing folders, certificates, model weights or dataset archives were packaged.

The reopened archive passed its integrity check. A fresh extraction with an isolated home directory and the M20 core environment created new simulation keys, completed 31 assessments in a three-second check and verified all 32 events including shutdown. The desktop command checks and documentation links passed. All 212 video frames decoded at 1120 by 600 and four frames per second.

For another classroom machine, extract the source and follow the [clean installation steps](../m20/README.md#clean-windows-deployment). The included video can be played independently. Trained model inference requires the separate AI environment. Physical validation and the student's on-camera submission remain open.
