# How it works

You can read this without knowing anything about image generators. The code links lead to the exact spot.

- [From a sentence to a picture](#from-a-sentence-to-a-picture)
- [Why the picture is always the same](#why-the-picture-is-always-the-same)
- [How it got fast](#how-it-got-fast)
- [How the model got small](#how-the-model-got-small)

## From a sentence to a picture

The trick behind most image generators sounds backwards. You show a model countless pictures with noise on top, and it
learns to point out the noise. Then you hand it nothing but noise, tell it what the picture is supposed to show, and let
it take away everything that does not belong there. What remains is a picture that never existed before.

**1. Words** ([words.blood](../src/words.blood)). Models calculate, they do not read. So the sentence is cut into pieces
from a list of 49,408, and each piece becomes its number. Common words are one piece, rare ones are several:
*hummingbird* is one, *antidisestablishmentarianism* is six. There is room for 75 pieces, plus a mark at either end.

**2. Meaning** (`Model.read` in [sdxs.blood](../src/sdxs.blood)). A text model with twelve layers looks at all the
pieces together, because *a light bulb* and *a light breeze* do not share the same *light*. Its answer is 768 numbers for
each of the 77 places. Sentences that mean similar things get similar numbers, which is why you can blend two of them.

**3. Noise** ([noise.blood](../src/noise.blood)). The seed picks the noise. A picture of 512x512 pixels starts as four
layers of 64x64 random numbers, because the model paints on a small scale and leaves the fine work for step 5. The random
numbers are the ones PyTorch draws on an NVIDIA card for the same seed, up to rounding.

**4. Picture** (`Model.paint` and `find_noise` in [sdxs.blood](../src/sdxs.blood)). The largest model, 1.26 GB in the
original, goes over the noise three times, each time at half the size, so that it first sees details and then the whole
scene. On the way back up it is reminded of what it saw on the way down. At every size it compares the picture with the
words. Other models repeat this 20 or 50 times. SDXS was trained to do it once.

**5. Color** (`decode` in [sdxs.blood](../src/sdxs.blood)). A small decoder doubles the size three times and turns the
four layers into red, green and blue.

**6. File** ([picture.blood](../src/picture.blood)). The pixels go into a PNG, and the recipe goes in with them.

## Why the picture is always the same

A computer rounds after every calculation. That is why the order matters: `(a + b) + c` is often not quite the same as
`a + (b + c)`. A picture takes hundreds of billions of these steps, and fast software spreads them over many cores and
adds things up in whatever order suits the processor. PyTorch, for example, [does not promise the same result on two
platforms, even with the same seed](https://pytorch.org/docs/stable/notes/randomness.html).

Sanguine follows five rules:

1. **Only calculations with one right answer.** The standard for floating-point numbers, IEEE 754, fixes the result of
   `+ - * /` and the square root to the last bit. Nothing else is used on the numbers of a picture.
2. **No shortcuts in between.** Many processors can multiply and add in one go and round only once. That gives another
   result than rounding twice, so Sanguine never does it.
3. **Its own functions.** e<sup>x</sup> and the like are computed differently by every system library.
   [math.blood](../src/math.blood) builds them from rule 1.
4. **One fixed order for every sum.** Each function has a definition: the plainest loop there is. The fast version may
   work on many sums at once, but inside each sum it keeps to the order of the definition. So it does not matter how many
   threads there are, or how the work is cut up.
5. **One fixed compiler.** The noise and one other small step use `sin`, `cos`, `ln` and `exp` from Blood's standard
   library, which is written in Blood as well. A new version could compute them differently, so Sanguine is built with
   Blood 0.0.26 only, until the tests say that a newer one agrees.

[engine_tests.blood](../src/engine_tests.blood) compares every fast function with its plain loop, bit by bit. On top of
that, the [tests on GitHub](https://github.com/miro-helmke/sanguine/actions/workflows/ci.yml) redraw the pictures in
[gallery](../gallery) on every kind of computer that Sanguine supports.

The first word of a recipe, `sanguine1`, names the version of all this. If a line ever has to give another picture, the
number goes up. An old line never quietly turns into something new.

## How it got fast

Nearly all the time goes into one operation: multiply a table of weights with a table of inputs.
[kernel.blood](../src/kernel.blood) does that for 6 rows and 16 columns at a time, which is as much as fits into the
fastest memory of the processor, its registers. Around it there are three ideas:

- **Work in small bites.** Everything is cut into blocks of 288 inputs, so that the numbers in use stay in the first-level
  cache.
- **Bring the inputs to the weights.** The weights are read right where they lie in the model file, which is mapped into
  memory and never copied. Only the inputs are lined up to match.
- **Give each thread whole rows.** Threads never write to the same place, so they never wait for each other. That is why a
  tensor's rows come before its channels ([tensor.blood](../src/tensor.blood)).

A 512x512 picture takes about 7 seconds on four cores of an AMD EPYC server at 2 GHz, and needs about 670 MB of memory,
two thirds of which are the model. `blood run examples.speed.main --release` measures the kernel on your computer.

## How the model got small

The published model stores every weight in 32 bits. Sanguine rounds the large tables to 8 bits per weight when it starts
for the first time ([shrink.blood](../src/shrink.blood)): each run of 288 weights is divided by a factor of its own, so
that the largest one just fits. The small layers, where every bit counts, stay as they are. 1.77 GB become 452 MB.

This changes fine details. For the same seed, Sanguine draws the same scene as the original software, but not exactly the
same pixels. Between two computers that run Sanguine there is no difference at all: the shrinking follows the same five
rules, and the program compares the checksum of the result.
