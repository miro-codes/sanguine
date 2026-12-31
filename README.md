[![BloodPkg](https://bloodpkg.org/badge/miro-codes/sanguine.svg)](https://bloodpkg.org/pkg/miro-codes/sanguine/)

<p align="center">
  <img src="assets/banner.webp" width="100%" alt="Sanguine. Pictures from words. Written from scratch in Blood.">
</p>

<p align="center">
  <a href="https://github.com/miro-codes/sanguine/actions/workflows/ci.yml"><img src="https://github.com/miro-codes/sanguine/actions/workflows/ci.yml/badge.svg?branch=main" alt="Tests"></a>
  <a href="https://github.com/miro-codes/sanguine/releases/latest"><img src="https://img.shields.io/github/v/release/miro-codes/sanguine?color=C8412E&label=release" alt="Latest release"></a>
  <a href="https://blood-lang.org"><img src="https://img.shields.io/badge/Blood-0.0.26-8E2519" alt="Written in Blood 0.0.26"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2B1A16" alt="MIT license"></a>
</p>

<h3 align="center">A picture in about a second. On the processor, without a graphics card.</h3>

<p align="center">
  <a href="#how-fast-it-is">
    <picture>
      <source media="(max-width: 900px)" srcset="assets/speed-small.svg">
      <source media="(prefers-color-scheme: dark)" srcset="assets/speed-dark.svg">
      <img src="assets/speed-light.svg" width="100%" alt="Seconds for one picture: 0.6 on an AMD EPYC 9V45, 1.1 on an Intel Xeon 8573C, 1.2 on an Apple M1, 2.3 on an AMD EPYC 7763">
    </picture>
  </a>
</p>

<p align="center"><sub>Measured, for one picture of 512x512 pixels with the model SDXS-512-DreamShaper. <a href="#how-fast-it-is">More processors, and how PyTorch does</a></sub></p>

<table>
  <tr>
    <td width="33%"><img src="gallery/a-red-fox-in-the-snow-7.png" alt="A red fox sitting in the snow between trees"><br><sub>a red fox in the snow</sub></td>
    <td width="33%"><img src="gallery/a-lighthouse-on-a-cliff-in-a-thunderstorm-oil-painting-3.png" alt="A lighthouse on a cliff, lightning over a dark sea"><br><sub>a lighthouse on a cliff in a thunderstorm, oil painting</sub></td>
    <td width="33%"><img src="gallery/a-closeup-picture-of-an-old-man-standing-in-the-rain-42.png" alt="Portrait of an old man under a black umbrella in the rain"><br><sub>a close-up picture of an old man standing in the rain</sub></td>
  </tr>
  <tr>
    <td><img src="gallery/a-cozy-wooden-cabin-by-a-mountain-lake-at-night-stars-warm-5.png" alt="A lit cabin by a mountain lake under a starry sky"><br><sub>a cozy wooden cabin by a mountain lake at night, stars, warm light in the windows</sub></td>
    <td><img src="gallery/a-hummingbird-drinking-from-a-red-flower-macro-photo-4.png" alt="A green hummingbird in front of a red flower"><br><sub>a hummingbird drinking from a red flower, macro photo</sub></td>
    <td><img src="gallery/a-futuristic-city-street-at-night-in-the-rain-neon-signs-8.png" alt="A wet city street at night, lit by neon signs"><br><sub>a futuristic city street at night in the rain, neon signs, reflections</sub></td>
  </tr>
</table>

<p align="center"><sub>All drawn by Sanguine, and so is the landscape at the top. <a href="gallery">More pictures</a></sub></p>

**Type a sentence, get a picture.** On your own computer: no account, no cloud, no graphics card, no Python.

Sanguine is a small framework for making pictures from text, written from scratch in
[Blood](https://blood-lang.org). There is no PyTorch underneath, no CUDA and no maths library. Every step from
your words to the finished picture is in fewer than 4,000 lines of Blood that you can read yourself.

And it is exact. **The same line gives the same picture, down to the last bit**, on every computer it runs on.

## How fast it is

<picture>
  <source media="(max-width: 900px)" srcset="assets/speed-chart-small.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/speed-chart-dark.svg">
  <img src="assets/speed-chart-light.svg" width="100%" alt="A chart of the times in the table below">
</picture>

<details>
<summary><b>The same as a table</b></summary>

| Processor | | Cores | System | Sanguine | PyTorch |
|---|---|---|---|--:|--:|
| AMD EPYC 9V45 | Zen 5, as in Ryzen 9000 | 2 | Linux | **0.6 s** | 0.8 s |
| Intel Xeon 6975P-C | Granite Rapids | 2 | Linux | **0.9 s** | 0.7 s |
| AMD EPYC 9V74 | Zen 4, as in Ryzen 7000 | 2 | Linux | **0.9 s** | 1.7 s |
| Intel Xeon 8573C | Emerald Rapids | 2 | Linux | **1.1 s** | 2.2 s |
| Arm Neoverse-V3 | cloud server | 4 | Linux | **1.1 s** | 1.0 s |
| Apple M1 | Macs from 2020 | 3 | macOS | **1.2 s** | 3.7 s |
| Arm Neoverse-N2 | cloud server | 4 | Linux | **1.3 s** | 1.1 s |
| Intel Xeon 8370C | Ice Lake | 2 | Windows | **1.5 s** | 2.9 s |
| AMD EPYC 7763 | Zen 3, as in Ryzen 5000 | 2 | Windows | **2.3 s** | 3.6 s |

</details>

**The model** is the same in every row:

| Model | Steps | Weights | On disk | Memory while drawing |
|---|---|---|---|---|
| [SDXS-512-DreamShaper](https://huggingface.co/IDKiro/sdxs-512-dreamshaper) | 1 | 8 bits | 454 MB | 680 MB |

**The computers** are the ones GitHub lends out for tests, with just two to four cores each. PyTorch drew the same
picture with the same model on the same computer. It got to try 32 and 16 bits per number, and its best time counts. On
three processors that are made for these 16 bits, PyTorch is slightly faster. On the other six, Sanguine takes between a
third and three quarters of the time. You can check all of it: [the script](compare/pytorch.py),
[the runs](https://github.com/miro-codes/sanguine/actions/workflows/compare.yml).

**With a drawing**, it takes longer: 2.1 s for 512x512 on a Ryzen 7 5700X that lends it only 4 of its 16 threads, and 0.75 s
for the quick picture while you paint. **[How smoothly it runs](docs/performance.md)** is an honest assessment, also of
Blood, the language it is written in.

**How fast is yours?** `sanguine --speed` draws the picture three times and prints your processor and the time.
[Send it in](https://github.com/miro-codes/sanguine/issues/new?template=speed.yml), and it gets a row.

## Get started

### 1. Install it

**Linux or Mac.** Open a terminal, paste this line and press Enter:

```bash
curl -fsSL https://raw.githubusercontent.com/miro-codes/sanguine/main/install.sh | sh
```

**Windows 10 or 11.** Open PowerShell, paste this line and press Enter:

```powershell
irm https://raw.githubusercontent.com/miro-codes/sanguine/main/install.ps1 | iex
```

You would rather not paste lines into a terminal? Take the file for your computer from the
[releases](https://github.com/miro-codes/sanguine/releases/latest), unpack it and start `sanguine`. macOS and Windows
then warn you, because they do not know the program yet. With the lines above, they do not.

### 2. Draw something

```bash
sanguine a red fox in the snow
```

The picture lands in the folder you are in. Or type just `sanguine`: it asks what you want to see, draws it, shows
it to you, and asks again.

**The first start takes a few minutes.** Sanguine then fetches its picture model from Hugging Face (1.77 GB) and
shrinks it to 454 MB. This happens once. From then on it needs no internet, and nothing you type leaves your computer.

<details>
<summary><b>What does my computer need?</b></summary>

- 64-bit Linux (Intel, AMD or ARM), macOS 15 or newer (Apple or Intel), or Windows 10 or 11 (Intel or AMD)
- 2.3 GB of free disk space for the first start, half a gigabyte afterwards
- 1 GB of free memory
- For drawings: 1 GB more for the first time, and 193 MB afterwards
- No graphics card

</details>

<details>
<summary><b>How do I get rid of it again?</b></summary>

Delete the program and the model. That is all there is.

| | Program | Model |
|---|---|---|
| Linux | `~/.local/bin/sanguine` | `~/.cache/sanguine` |
| macOS | `~/.local/bin/sanguine` | `~/Library/Caches/sanguine` |
| Windows | `%LOCALAPPDATA%\Programs\Sanguine` | `%LOCALAPPDATA%\sanguine` |

</details>

## Everyday use

| You want | You type |
|---|---|
| a picture | `sanguine a red fox in the snow` |
| four versions to choose from | `sanguine a red fox in the snow -n 4` |
| one certain version again | `sanguine a red fox in the snow --seed 7` |
| a wide or a tall picture | `sanguine a red fox in the snow --size 768x512` |
| a file name of your own | `sanguine a red fox in the snow --out fox.png` |
| to see it right away | `sanguine a red fox in the snow --open` |
| a whole list, one sentence per line | `cat sentences.txt \| sanguine` |
| to be asked | `sanguine` |
| to paint, and see the picture follow | `sanguine --paint` |
| a picture that follows a drawing | `sanguine a cottage in a meadow --sketch house.png` |
| to change a picture, and keep the rest | `sanguine --from a-cottage-in-a-meadow-7.png a cottage in winter` |
| everything else | `sanguine --help` |

**Good sentences** are in English and say what is in the picture, where it is, and what it should look like:
*a lighthouse on a cliff in a thunderstorm, oil painting*. Words such as *macro photo*, *watercolor*, *cinematic* or
*red chalk drawing* change the whole style. If the first picture is not it, `-n 4` often has a better one.

**Put the sentence in quotes** if it contains commas, apostrophes or other signs, because terminals read some of them as
commands: `sanguine "a lighthouse on a cliff, oil painting"`. When Sanguine asks you, no quotes are needed.

## Draw, and the picture follows

```bash
sanguine --paint
```

opens a window with two sheets. On the left you draw, with a pen and an eraser. On the right the picture changes while
you do, and it follows your lines. Change the sentence, and the same drawing becomes something else:

<img src="assets/sketch.webp" width="100%" alt="A house drawn with a few lines, the painting of a cottage that follows them, the same cottage in snow at night, and once more with a moon where a circle was added">

While the pen is down, small pictures keep up with it. When you lift it, the full one comes. *Save* puts it into the
folder you are in, and *Open* brings a saved one back, with its sentence and its drawing. The window is a page in your
browser, but nothing leaves your computer: only this computer can reach it, and it ends when you close it.

The first time, Sanguine fetches a second model for this (746 MB, shrunken to 193 MB). It also works with a drawing from any
other program: `--sketch` takes PNG and SVG files with dark lines on white, and `--strength` says how closely to follow
them, from 0 to 100.

## For AI agents

`sanguine --mcp` lets an AI agent draw pictures, look at them and change them, with words and with sketches of its own. In
Claude Code, for example:

```bash
sanguine --fetch
claude mcp add sanguine -- sanguine --mcp --folder ~/Pictures/sanguine
```

**[Sanguine for AI agents](docs/agents.md)** has the tools, other programs, and the way without a protocol.

## One line, one picture

After every picture, Sanguine prints two things:

```
a-red-fox-in-the-snow-7.png  (1.2 s)
  recipe       sanguine1 seed=7 512x512 a red fox in the snow
  fingerprint  8231195a601da4b5
```

The **recipe** is the whole picture in one line of text. Send it to a friend, and they get your picture. Not a similar
one: the same one, every pixel of it. They start `sanguine` and paste the line, or type it in quotes:

```bash
sanguine "sanguine1 seed=7 512x512 a red fox in the snow"
```

The **fingerprint** is short enough to compare over the phone. If it is the same, so is the picture.

If the picture follows a drawing, the recipe names the fingerprint of that drawing, too. The drawing does not fit into a
line, so pass on the PNG file, which has it inside.

The recipe is also inside every PNG file that Sanguine writes. So a picture can be checked at any time, on any
computer: Sanguine reads the recipe, draws the picture again and compares every single pixel.

```console
$ sanguine --check gallery
gallery/a-closeup-picture-of-an-old-man-standing-in-the-rain-42.png  same, to the last bit
gallery/a-red-fox-in-the-snow-7.png  same, to the last bit
...
```

That is unusual. Computers round the result of every calculation, and image generators do billions of them, spread
over many cores in whatever order is fastest. So the same seed usually gives a slightly different picture on another
graphics card. Sanguine calculates with whole numbers wherever it matters, and those do not round. The
[tests](https://github.com/miro-codes/sanguine/actions/workflows/ci.yml) redraw the gallery on Linux, macOS and Windows,
on Intel, AMD, ARM and Apple processors, for every change. A single wrong pixel stops them.

## Use it in your own program

Sanguine is a library first, and the program is a thin layer on top. Add it to a Blood project:

```bash
blood pkg add github:miro-codes/sanguine@v0.2.0 --caps Scheduler
```

From a sentence to a picture takes three calls:

```blood
namespace myapp

pub fn main() needs { std.sys.Fs } fails { std.sys.IoError, sanguine.Problem } {
    let file = std.sys.Fs.read("sdxs-512.sanguine")?
    let model = sanguine.Model.open(file)?
    provide { std.tasks.PoolTasks } {
        let picture = model.draw("a red fox in the snow", seed: 7)?
        std.sys.Fs.write("fox.png", picture.png("drawn with Sanguine"))?
    }
}
```

The file `sdxs-512.sanguine` is the picture model. The program `sanguine` leaves it in `~/.cache/sanguine` after its first
start ([on macOS and Windows](docs/library.md#draw-a-picture) in another folder).

`--caps Scheduler` allows it to use several threads, and that is all it ever asks for. It cannot open a file or a
connection, and the Blood compiler guarantees that. It takes bytes and gives back a picture. The rest is up to you.

You can also stop halfway: `read` turns a sentence into its meaning, and `paint` turns a meaning into a picture.
Blend two meanings, and one picture turns into the other ([examples/morph.blood](examples/morph.blood)):

<img src="assets/morph.webp" width="100%" alt="Five pictures: a red fox in the snow turns step by step into a white owl in the snow">

**[The library, function by function](docs/library.md)**, with its building blocks for your own models, and how to use
Sanguine from **JavaScript** through WebAssembly.

## How it works

| | Step | What happens | Where |
|---|---|---|---|
| 1 | Words | The sentence is cut into up to 75 pieces, and every piece gets a number. | [words.blood](src/words.blood) |
| 2 | Meaning | A text model reads them all together and answers with 59,136 numbers that say what they mean. | [sdxs.blood](src/sdxs.blood) |
| 3 | Noise | The seed picks one of 2<sup>64</sup> patterns of random noise. | [noise.blood](src/noise.blood) |
| 4 | Picture | A second model looks at the noise, keeps the meaning in mind, and removes everything that does not belong into the picture. In one step. | [sdxs.blood](src/sdxs.blood) |
| 5 | Color | A small third model turns the result into red, green and blue. | [sdxs.blood](src/sdxs.blood) |
| 6 | File | The picture goes into a PNG, together with its recipe. | [picture.blood](src/picture.blood) |

All three models are made of the same few parts: [convolution](src/conv.blood), [attention](src/attention.blood) and
[normalization](src/norm.blood). [How it works](docs/how-it-works.md) explains them, how they got fast, and how they
stay exact.

## What it cannot do

- **Hands, legs and letters** often go wrong. The model is small and draws in a single step.
- **It understands English.** Other languages give a picture, but rarely the one you meant.
- **512x512 is its home.** Larger pictures work well for landscapes, but tend to show a person or an animal twice.
- **It runs on the processor only.** A good graphics card with other software is faster.
- **It has no filter.** The model learned from pictures on the internet. Look at what it drew before you pass it on.
- **It draws with one model** so far, and one more that looks at drawings. The building blocks are there for others.

## Build it yourself

You need [Blood 0.0.26](https://github.com/anomalyco/blood/releases/tag/v0.0.26) and Clang 16 or newer, on Linux with LLD.

```bash
git clone https://github.com/miro-codes/sanguine
cd sanguine
blood build app.main --lto thin -o sanguine
blood test --release
```

With `BLOOD_CPU=native` in front of `blood build`, you get the fastest version for your own processor.

[CONTRIBUTING.md](CONTRIBUTING.md) has the one rule that everything here follows, and what to run before a pull
request.

## Credits and licenses

**Sanguine** itself is free to use, change and pass on under the [MIT license](LICENSE).

**The picture model is not part of this repository.** Everybody fetches the original from its authors, and it has a
license of its own. It is [SDXS-512-DreamShaper](https://huggingface.co/IDKiro/sdxs-512-dreamshaper) by Yuda Song, Zehao
Sun and Xuanwu Yin ([paper](https://arxiv.org/abs/2403.16627)), under OpenRAIL++
([full text](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md)). The
[model for drawings](https://huggingface.co/IDKiro/sdxs-512-dreamshaper-sketch) is theirs as well, under the same license.
The authors claim no rights in the pictures you make, but the license rules out some uses, such as harassing people or
spreading false information to harm them. The model builds on [DreamShaper](https://huggingface.co/Lykon/dreamshaper-8) by Lykon, on
[TAESD](https://github.com/madebyollin/taesd) by Ollin Boer Bohan and on [CLIP](https://github.com/openai/CLIP) by
OpenAI. Thank you all.

**The name.** *Sanguine* means blood-red, and it is the name of the red chalk that Leonardo da Vinci drew with.
The [logo and colors](docs/brand.md) follow from there. Sanguine is an independent project and not affiliated with the
makers of Blood.
