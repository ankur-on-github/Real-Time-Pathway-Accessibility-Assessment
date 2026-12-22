"""Depth-only adaptation of shahalam22/WalkSafe models.py."""

from functools import lru_cache
from pathlib import Path
import sys

REVISION = "de816c8ce7168afcb231f96d501d72b869d0beda"


@lru_cache(maxsize=1)
def load():
    """Prefer a local snapshot. Otherwise use the pinned Hugging Face cache."""
    import torch
    from transformers import DepthProForDepthEstimation, DepthProImageProcessorFast

    device = "cuda" if torch.cuda.is_available() else "cpu"
    if device == "cpu":
        torch.set_num_threads(min(6, torch.get_num_threads()))
    local = Path(sys.prefix) / "DepthPro"
    if local.is_dir():
        source = str(local)
        weights = local / "model.safetensors"
        if not weights.exists() or weights.stat().st_size != 1904185492:
            raise RuntimeError("Incomplete Depth Pro weights in " + str(local))
        options = {"local_files_only": True}
    else:
        source = "apple/DepthPro-hf"
        options = {"revision": REVISION}
    processor = DepthProImageProcessorFast.from_pretrained(source, **options)
    model = DepthProForDepthEstimation.from_pretrained(
        source, use_safetensors=True,
        dtype=torch.float16 if device == "cuda" else torch.float32,
        **options,
    )
    return processor, model.to(device).eval(), device
