"""Draws the picture of `sanguine --speed` with PyTorch, as the page of the model describes it.

    pip install torch diffusers transformers accelerate
    python compare/pytorch.py
"""

import os
import platform
import time

import diffusers
import torch

pipe = diffusers.StableDiffusionPipeline.from_pretrained("IDKiro/sdxs-512-dreamshaper", torch_dtype=torch.float32)
pipe.set_progress_bar_config(disable=True)

best = float("inf")
# PyTorch starts with one thread per core. Where a core runs two threads, try both and keep the better time.
for threads in sorted({torch.get_num_threads(), os.cpu_count()}):
    torch.set_num_threads(threads)
    for _ in range(4):
        start = time.perf_counter()
        pipe("a red fox in the snow", num_inference_steps=1, guidance_scale=0, generator=torch.Generator().manual_seed(7))
        seconds = time.perf_counter() - start
        print(f"  {threads} threads: {seconds:.1f} s", flush=True)
        best = min(best, seconds)

print(f"\n| PyTorch {torch.__version__}, diffusers {diffusers.__version__} | {platform.system()} {platform.machine()} | {best:.1f} s |")
