# The library, function by function

- [Draw a picture](#draw-a-picture)
- [Stop halfway](#stop-halfway)
- [Follow a sketch](#follow-a-sketch)
- [Recipes](#recipes)
- [Building blocks for your own models](#building-blocks-for-your-own-models)
- [Make a model file](#make-a-model-file)
- [JavaScript and WebAssembly](#javascript-and-webassembly)

Add Sanguine to a [Blood](https://blood-lang.org) project with

```bash
blood pkg add github:miro-helmke/sanguine@v0.1.0 --caps Scheduler
```

and pin Blood itself to version 0.0.26 (`toolchain: "0.0.26"` in your `workspace.blood`). Another version may round
differently, and then the same line no longer gives the same picture.

**Build your program with `--lto thin`**, as in `blood build app.main --lto thin -o app`. On some processors it is several
times faster that way. Add `BLOOD_CPU=native` in front if the program only has to run on your own computer.

`--caps Scheduler` allows the library to use several threads. It never touches files, the network or the clock: it takes
bytes and returns bytes, so it runs anywhere.

## Draw a picture

```blood
let model = sanguine.Model.open(file)?
let picture = model.draw("a red fox in the snow", seed: 7, width: 768, height: 512)?
std.sys.Fs.write("fox.png", picture.png("any text you like"))?
```

| | |
|---|---|
| `Model.open(file)` | Reads the table of contents of a model file. It borrows the bytes, so nothing is copied and it takes no time. |
| `model.draw(sentence, seed:, width:, height:)` | Draws one picture. Leave out what you do not need: the seed is 1, the size is 512x512. |
| `picture.rgb` | The pixels, three bytes each, row by row. `picture.width` and `picture.height` go with them. |
| `picture.png(note)` | The bytes of a PNG file with a line of text inside. |
| `Picture.read(file)` | Reads such a PNG back, with its text. `None` for files from elsewhere. |
| `picture.fingerprint()` | 16 characters that differ as soon as one pixel differs. |

**Which file?** After its first start, the program `sanguine` leaves the model at `~/.cache/sanguine/sdxs-512.sanguine`
(macOS: `~/Library/Caches/sanguine`, Windows: `%LOCALAPPDATA%\sanguine`). Map it with
`std.sys.Fs.mmap_ro_os` rather than reading it, and several programs share the memory. [app/main.blood](../app/main.blood)
shows how.

**When something is wrong**, functions fail with `sanguine.Problem`, and `what` says in plain words what it is.

**Threads.** Everything that takes time asks for `std.tasks.Tasks`. `provide { std.tasks.PoolTasks }` gives it all cores,
and `BLOOD_THREADS=2` in the environment limits them. The picture is the same either way.

## Stop halfway

`draw` is `read` followed by `paint`. In between lies the meaning of the sentence, and you can do things with it:

```blood
let from = model.read("a red fox in the snow")?
let to = model.read("a white owl in the snow")?
let picture = model.paint(sanguine.blend(from, to, 0.5), seed: 7)?
```

| | |
|---|---|
| `model.read(sentence)` | The meaning: 768 numbers for each of 77 places. |
| `sanguine.blend(a, b, t)` | A meaning between two others. `t` runs from 0 (all `a`) to 1 (all `b`). |
| `model.paint(meaning, seed:, width:, height:)` | From a meaning to a picture. |

[examples/morph.blood](../examples/morph.blood) turns this into a row of pictures:

```bash
blood run examples.morph.main --release -- ~/.cache/sanguine/sdxs-512.sanguine "a red fox in the snow" "a white owl in the snow" 7
```

<img src="../assets/morph.webp" width="100%" alt="Five pictures: a red fox in the snow turns step by step into a white owl in the snow">

## Follow a sketch

A second model, the `Guide`, looks at a drawing and tells the first one where things belong:

```blood
let guide = sanguine.Guide.open(guide_file)?
let sketch = sanguine.Sketch.new(512, 512)
sketch.svg("<circle cx='256' cy='200' r='90'/>")?
let on = sanguine.Canvas { seed: 7 }
let picture = model.trace(model.read("a full moon over the sea")?, guide, sketch, 80, on)?
std.sys.Fs.write("moon.png", picture.png("any text you like", .Some(sketch)))?
```

| | |
|---|---|
| `Guide.open(file)` | Opens the guide, which `sanguine --fetch` leaves next to the model as `sdxs-512-sketch.sanguine`. |
| `Sketch.new(width, height)` | Empty paper. `sketch.ink` has one byte per pixel, from 0 for paper to 255 for a line. |
| `Sketch.read(file, width, height)` | A drawing from an SVG or PNG file. |
| `sketch.svg(text)` | Draws SVG shapes on top. [Which ones](agents.md#sketches) |
| `sketch.stroke(from, to, width)` | Draws one straight piece of a line. |
| `sketch.fit(width, height)` | The same drawing in another size, with its proportions. |
| `model.trace(meaning, guide, sketch, strength, canvas)` | Like `paint`, but following the sketch, which has the size of the picture. `strength` goes from 0 to 100. At 0, and for empty paper, the picture is the one that `paint` gives. |
| `picture.png(note, sketch)` | Puts the sketch into the file, too, and `Sketch.inside(file)` finds it there. |

## Recipes

A recipe is everything that decides a picture, in one line: `sanguine1 seed=7 512x512 a red fox in the snow`.

| | |
|---|---|
| `Recipe.read(line)` | Takes a line apart. `None` if it is just a sentence. |
| `recipe.line()` | Puts it back together. |
| `recipe.sentence`, `recipe.canvas` | What to pass to `model.draw`. |
| `recipe.follow` | If the picture follows a sketch: its fingerprint `ink` and the `strength`. |

Pass `recipe.line()` to `picture.png`, and `sanguine --check` can check the file.

## Building blocks for your own models

SDXS is 250 lines on top of these functions ([sdxs.blood](../src/sdxs.blood)). They are made for models that work on
pictures and text, and they all keep the promise that the result is the same on every computer.

A `Tensor` has channels, rows and columns: `x.at(c, y, x)`. A sentence is a tensor with a single row. A `Layer` holds the
weights and biases of one layer and points straight into the model file.

| | |
|---|---|
| `Weights.open(file)` | Opens any [safetensors](https://github.com/huggingface/safetensors) file with 32-bit weights, or a shrunken one. |
| `Weights.open_torch(file)` | Opens a `.bin` file of PyTorch with 32-bit weights. Such files are small programs, but this only reads them and runs nothing. |
| `weights.layer(name, count, outputs)` | The layer `name.weight` with `name.bias`, after checking the number of weights. |
| `weights.table(name, rows, width)` | Rows to look up, such as the meaning of each word: `table.at(row, i)`. |
| `squeeze(weight, outputs, window)` | Rounds 32-bit weights to bytes. You get the `weight` and the `scale` of a `Layer`. |
| `conv(x, layer, channels, window:, stride:, zoom:, shift:, plus:, act:)` | A convolution to `channels` outputs. `stride: 2` halves the size, `zoom: 2` doubles it first. `shift` adds one number per channel, `plus` adds a whole tensor, `act` ends with `.Relu`, `.Silu` or `.QuickGelu`. |
| `linear(x, layer, channels)` | A dense layer, applied to every pixel or word. |
| `attention(q, k, v, heads:, tokens:, causal:)` | Every pixel or word of `q` looks at those of `k` and collects from `v`. |
| `gate(x)` | One half of the channels times the GELU of the other half. |
| `group_norm(x, layer, eps:, act:)`, `layer_norm(x, layer)` | Normalization, over 32 groups of channels or over the channels of each word. |
| `add(mut a, b)`, `concat(a, b)`, `upsample(x)` | Add in place, put the channels side by side, double the size. |
| `noise(c, h, w, seed)` | Random numbers, the same as PyTorch draws on an NVIDIA card for this seed. |
| `Vocabulary.read(merges)`, `vocabulary.tokens(sentence)` | The tokenizer of CLIP, from its `merges.txt`. |

For example, the block that most image models are built from, two convolutions with a shortcut around them:

```blood
fn block(w: sanguine.Weights, name: str, x: sanguine.Tensor) -> sanguine.Tensor needs { std.tasks.Tasks, sanguine.Memory } fails { sanguine.Problem } {
    let c = x.c
    let a = sanguine.group_norm(x, w.layer("$name.norm1", c, c)?, act: .Silu)
    let b = sanguine.conv(a, w.layer("$name.conv1", c * c * 9, c)?, c, window: 3)
    let d = sanguine.group_norm(b, w.layer("$name.norm2", c, c)?, act: .Silu)
    sanguine.conv(d, w.layer("$name.conv2", c * c * 9, c)?, c, window: 3, plus: x.data)
}
```

**Threads and memory.** Put `provide { std.tasks.PoolTasks, sanguine.Memory.Shelf } { ... }` around your model. The first
gives it all cores. The second hands out the memory for every result and takes it back when you say `x.done()`, so that the
next layer can have it. Leaving out `done` costs a little time, nothing else.

## Make a model file

`Shrinker` collects published files into one and rounds the large layers to 8 bits per weight:

```blood
let s = sanguine.Shrinker.new(500000000)
s.keep("merges", merges)
s.add("text", sanguine.Weights.open(text_model)?, "-")?
s.add("unet", sanguine.Weights.open(unet)?, "-")?
s.add("vae", sanguine.Weights.open(decoder)?, "encoder.")?
let file = s.finish("{\"source\":\"where the weights come from\"}")?
```

The last argument of `add` leaves out all tensors whose names start with it. `Weights.open` reads the result. It is laid
out like a safetensors file, but the bytes of the large layers have an order of their own, so other tools cannot use it.
[app/fetch.blood](../app/fetch.blood) makes the model of the program this way.

## JavaScript and WebAssembly

Every [release](https://github.com/miro-helmke/sanguine/releases/latest) has a `sanguine-wasm.tar.gz` with
`sanguine.wasm` (640 KB) and [sanguine.mjs](../web/sanguine.mjs):

```js
import { readFileSync } from 'node:fs'
import { load } from './sanguine.mjs'

const sanguine = await load(readFileSync('sanguine.wasm'), readFileSync('sdxs-512.sanguine'))
const { width, height, rgb } = sanguine.draw('a red fox in the snow', { seed: 7, width: 256, height: 256 })
```

The pictures are the same as everywhere else, bit for bit. WebAssembly runs on one core here, so a 512x512 picture takes 9
to 35 seconds, depending on the processor, and about 700 MB of memory. `draw` blocks until it is done: in a browser, call it
from a worker.

To build it yourself:

```bash
blood build web --lto thin --target wasm32-unknown-unknown --emit cdylib -o sanguine.wasm
node web/check.mjs sanguine.wasm ~/.cache/sanguine/sdxs-512.sanguine "a red fox in the snow" 7 256x256
```
