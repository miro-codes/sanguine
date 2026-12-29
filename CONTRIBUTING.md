# Contributing

Bug reports, ideas and pull requests are welcome. If you plan something larger, open an issue first, so that nobody
works for nothing.

## The one rule

**The same recipe gives the same picture, on every computer, for good.**

Everything else can change. For code in `src/` this means:

- Only `+ - * /`, square roots, comparisons and bit patterns on the numbers of a picture. No fused multiply-add, and no
  functions from the system. [math.blood](src/math.blood) has the ones we need.
- Every sum of fractions has one fixed order, whatever the number of threads and however the work is cut up. Sums of whole
  numbers are free to run in any order, as long as they cannot overflow.
- A new operation comes with its plainest possible version in [engine_tests.blood](src/engine_tests.blood), and matches
  it bit by bit.

A faster way that changes the last bit of anything is a new version of the recipe (`sanguine2`). That is possible, but
it needs a very good reason. [How it works](docs/how-it-works.md) explains the background.

## Try it

You need [Blood 0.0.26](https://github.com/anomalyco/blood/releases/tag/v0.0.26), exactly this version, and Clang 16 or
newer, on Linux with LLD.

```bash
blood check                                     # does it make sense?
blood lint                                      # is it tidy?
blood test                                      # quick tests while you work
blood test --release                            # all tests, including a real picture
blood build app.main --lto thin -o sanguine     # the program
./sanguine --check gallery                      # does every picture still come out the same?
blood run examples.speed.main --release         # did it get faster?
```

Two of the tests need the picture model. They use the one that `sanguine` fetched on its first start and are skipped
without it.

## Where things are

| Folder | What is in it |
|---|---|
| `src/` | the library `sanguine`, without access to files or the network |
| `app/` | the program `sanguine`: options, questions, the first start |
| `web/` | the door for JavaScript |
| `examples/` | small programs that use the library |
| `gallery/` | pictures with their recipes inside, which the tests draw again |
| `compare/` | the times in the README, and the same picture with PyTorch |
| `docs/`, `assets/` | explanations, logo and banner |

## Style

Short, plain words, in code and in text. A comment says why, or what a number means, not what the line does. Someone who
has never seen an image generator should be able to follow.
