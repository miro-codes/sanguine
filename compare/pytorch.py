"""Draws the picture of `sanguine --speed` with PyTorch, as the page of the model describes it.

    pip install torch diffusers transformers accelerate
    python compare/pytorch.py
"""

import multiprocessing
import os
import platform
import time
from concurrent.futures import ProcessPoolExecutor, process

import diffusers
import torch


def layer(kind):
    """Seconds for a single layer, the best of three."""
    conv = torch.nn.Conv2d(320, 320, 3, padding=1, dtype=kind)
    x = torch.ones(1, 320, 64, 64, dtype=kind)
    best = float("inf")
    with torch.inference_mode():
        for _ in range(3):
            start = time.perf_counter()
            conv(x)
            best = min(best, time.perf_counter() - start)
    return best


def draw(kind):
    """Seconds for the picture with this kind of number, the best of four or eight."""
    best = float("inf")
    if layer(kind) > 2 * layer(torch.float32):
        print(f"  {kind}: this processor has no instructions for it and would need minutes", flush=True)
        return best
    pipe = diffusers.StableDiffusionPipeline.from_pretrained("IDKiro/sdxs-512-dreamshaper", torch_dtype=kind)
    pipe.set_progress_bar_config(disable=True)
    # PyTorch starts with one thread per core. Where a core runs two threads, try both.
    for threads in sorted({torch.get_num_threads(), os.cpu_count()}):
        torch.set_num_threads(threads)
        for _ in range(4):
            start = time.perf_counter()
            pipe("a red fox in the snow", num_inference_steps=1, guidance_scale=0, generator=torch.Generator().manual_seed(7))
            seconds = time.perf_counter() - start
            print(f"  {kind}, {threads} threads: {seconds:.1f} s", flush=True)
            best = min(best, seconds)
    return best


if __name__ == "__main__":
    best = float("inf")
    # The model comes with 32 bits per number. Newer processors are faster with 16.
    for kind in (torch.float32, torch.bfloat16):
        try:
            # A process of its own, because PyTorch crashes with 16 bits on some computers.
            with ProcessPoolExecutor(1, multiprocessing.get_context("spawn")) as pool:
                best = min(best, pool.submit(draw, kind).result())
        except process.BrokenProcessPool:
            print(f"  {kind}: PyTorch crashed", flush=True)
    print(f"\n| PyTorch {torch.__version__}, diffusers {diffusers.__version__} | {platform.system()} {platform.machine()} | {best:.1f} s |")
