# M11 · Dataset and AI development

Run from the repository root in an environment with CUDA-enabled PyTorch and torchvision. Install the remaining packages using `python -m pip install -r requirements-ai.txt`. Keep the original core environment available for the CPU prototype. Downloads use the curl executable and Python requests.

## M11.1 · Rebuild the local data

- `python acquire.py mobile` retrieves [Mobile Path Passability](https://huggingface.co/datasets/VasilchikovAV/Mobile_path_passability_dataset/tree/7eaeea41b2fb9708978e0b9c746b50b04c0cf3d6) from VasilchikovAV (CC BY-NC 4.0). Each file is checked against its Git blob ID or LFS SHA-256. Source files stay in `datasets/mobile`.
- `python acquire.py seoul` downloads [Seoul Sidewalk Accessibility](https://zenodo.org/records/22908353) to `datasets/seoul`. It verifies the publisher checksums, checks the image ZIP entries and matches filenames against the measurement CSV. Repeating the command reuses verified files and completed chunks. Allow at least 10 GB of temporary free space.

The mobile annotations distinguish visible free-space polygons from rectangular obstacle regions. Seoul contains field attributes on a different collection. Never merge its width labels into the mobile masks. Use Seoul separately once the imagery is paired. The 514 listed measurements range from 0.92 to 10.15 m. None is below the 90 cm example requirement. The local scale check remains pending.

All 1,011 mobile files passed checksum verification, including 994 JPEGs. The Seoul CSV and protocol ZIP passed their published MD5 checks. Image downloads are tracked separately.
