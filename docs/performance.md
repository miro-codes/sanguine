# How smoothly it runs

Sanguine is written from scratch in [Blood](https://blood-lang.org), a young programming language. Does that work out? An
assessment with measured numbers, and with the weak spots.

## In short

| | | |
|---|---|---|
| A picture from a sentence | **smooth** | 0.9 s on a desktop processor from 2022 |
| An agent that draws and changes pictures | **smooth** | ready in 25 ms, then about 2 s per step on a quarter of the processor |
| Painting live | **good, but no film** | the picture follows the pen about once a second, not 30 times |
| Large pictures with a drawing | **slow** | 3.4 s for 768x512 on a quarter of the processor |
| While it waits | **nothing to notice** | no measurable load |

## The numbers

Measured on 29 and 30 December 2026 on an AMD Ryzen 7 5700X (8 cores, 16 threads, 32 GB) with Windows 11. Unless it says
otherwise, Sanguine had only 4 of the 16 threads (`BLOOD_THREADS=4`), and other programs were running. So this is not the
best this processor can do, but what is left if you do something else at the same time.

| From a sentence, 512x512 | |
|---|--:|
| all 16 threads, version 0.1.0 | 0.9 s |
| 4 threads, version 0.1.0 | 1.1 to 1.6 s |
| 4 threads, with everything that is new since | 1.2 to 1.6 s |

What came later, drawings, agents and the paint program, did not make pictures from a sentence noticeably slower.

| With a drawing, 4 threads | Middle | Slowest |
|---|--:|--:|
| 256x256, the quick picture while the pen is down | 0.75 s | 0.80 s |
| 512x512, the full picture when it lifts | 2.1 s | 2.1 s |
| 768x512 | 3.4 s | 3.4 s |

| Everything around it | |
|---|--:|
| from the start of the program to its first answer to an agent | 25 ms |
| from the start of the paint program until the page can load | 43 ms |
| sending the drawing and the picture back and forth | 7 ms |
| load on the processor while drawing with 4 threads | 22 % |
| load while waiting | 0 % |
| most memory in use, with both models and a drawing of 768x512 | 1.1 GB |
| the program itself, a single file | 2.3 MB |

Nearly all of the time is the calculation of the picture. The rest is too short to feel.

**What painting feels like.** The page never waits in a queue: whatever you draw in the meantime is in the next picture. So
the picture is between one and two quick pictures behind your pen, 0.75 to 1.5 s here. That is enough to steer a picture
while you draw it. It is not enough to see it move under the pen.

**Not measured yet:** drawings with all threads, and drawings on Linux and macOS.

## Next to PyTorch

On nine other processors, both drew the same picture with the same model: [the table](../README.md#how-fast-it-is).
Sanguine was faster on six of them and took between a third and three quarters of the time. PyTorch was slightly faster on
the three that have special instructions for numbers with 16 bits.

This does not show that Blood is faster than the C++ inside PyTorch. Sanguine calculates with 8 bits per weight, and
PyTorch did with 16 or 32. It does show that nothing gets lost by using Blood: it reaches the same instructions of the
processor, without a line of C or assembly.

## What Blood is like for this

**What went well**

- **One small file.** No Python, no PyTorch, nothing to install next to it. That is why it starts in 25 ms.
- **Quick to work with.** Checking everything takes 3 s, building the whole program 18 s, building again without a change
  1.3 s, and all 36 tests 7 s, on about a quarter of the processor.
- **A function says what it touches.** Files, network and threads are part of its signature. So the library can
  promise that it opens no file, and the compiler checks it. Tests get a pretend disk and a pretend system instead.
- **The same bits everywhere.** The nine pictures in the [gallery](../gallery) come out the same as before, to the last bit,
  although much around them has changed.
- **One source, many systems.** Windows, Linux, macOS and WebAssembly are built from the same files.

**What did not**

- **It is young.** Sanguine needs exactly version 0.0.26, because a newer one could round something differently.
- **It needs a second tool.** To build a program, you have to install Clang as well.
- **You write a lot yourself.** Reading SVG, reading the files of PyTorch and the small web server of the paint program are
  all part of this repository.
- **Windows needs care.** `std.path.parent` only knows `/`, even on Windows, so new folders in a path with `\` were not
  created at first. There is a variant for Windows, but you have to know about it.

## Verdict

For single pictures and for agents, it runs smoothly, and the language is not what holds it back. For live painting, it is
quick enough to be fun and too slow to feel immediate. What would help there is less calculation per picture, and not
another language.

## Measure it yourself

```bash
sanguine --speed                       # a picture from a sentence, three times
BLOOD_THREADS=4 sanguine --speed       # the same with 4 threads
sanguine a cottage --sketch house.svg --json   # "seconds" is the time for a picture with a drawing
```
