# Sanguine for AI agents

An agent can draw with Sanguine, look at the result, and change it. Everything stays on your computer: no account, no key,
no costs per picture.

- [Connect it](#connect-it)
- [What the agent gets](#what-the-agent-gets)
- [Sketches](#sketches)
- [Without a connection: the command line](#without-a-connection-the-command-line)

## Connect it

First fetch the models. An agent would not wait that long:

```bash
sanguine --fetch
```

`sanguine --mcp` then speaks the [Model Context Protocol](https://modelcontextprotocol.io), which most agents know, over
standard input and output. In Claude Code, one line adds it:

```bash
claude mcp add sanguine -- sanguine --mcp --folder ~/Pictures/sanguine
```

Other programs want an entry like this in their settings:

```json
{
  "mcpServers": {
    "sanguine": { "command": "sanguine", "args": ["--mcp", "--folder", "/home/me/pictures"] }
  }
}
```

`--folder` is where the pictures go. Write the whole path of the program if the agent does not find it, and
`"env": { "SANGUINE_HOME": "..." }` if your models are not in the usual place.

## What the agent gets

| Tool | What it does | What it takes |
|---|---|---|
| `draw` | a new picture | `sentence`, and if wanted `sketch`, `strength`, `size`, `seed`, `file` |
| `change` | a picture again, with something different | `picture`, and whatever changes: `sentence`, `add`, `sketch`, `strength`, `size`, `seed`, `file` |
| `look` | shows a picture, its recipe and its sketch | `picture` |

`draw` and `change` answer with the picture itself and one line of JSON:

```json
{"file":"/home/me/pictures/a-cozy-cottage-in-a-meadow-7.png","recipe":"sanguine1-sketch seed=7 512x512 ink=9f3a...","sentence":"a cozy cottage in a meadow","seed":7,"size":"512x512","strength":80,"fingerprint":"5d0c...","seconds":1.3}
```

**The file is the memory.** Every PNG holds its recipe and its sketch. To go on from a picture, the agent names the file,
and what it does not mention stays as it was. That works after a restart, in another conversation, and with pictures that
you have drawn yourself in the paint program. An existing file is never replaced.

**The seed holds a picture together.** With the same seed, a new sentence gives a similar scene: the cottage stays where
it is, and only winter comes.

**Mistakes come back in plain words**, such as *a size is two numbers such as 768x512, not "big"*, so the agent can put
them right.

## Sketches

Words say what is in a picture, but hardly where. A sketch does. The agent writes it as [SVG](https://developer.mozilla.org/docs/Web/SVG),
in pixels of the picture:

```json
{
  "sentence": "a cozy cottage in a meadow, oil painting",
  "sketch": "<polygon points='120,260 256,140 392,260'/><rect x='150' y='260' width='212' height='170'/>",
  "seed": 7
}
```

`change` can then draw into the sketch. This puts a moon into the sky:

```json
{
  "picture": "/home/me/pictures/a-cozy-cottage-in-a-meadow-oil-painting-7.png",
  "sentence": "a cozy cottage in deep snow at night, oil painting",
  "add": "<circle cx='430' cy='80' r='40'/>"
}
```

<img src="../assets/sketch.webp" width="100%" alt="A house drawn with a few lines, the painting of a cottage that follows them, the same cottage in snow at night, and once more with a moon where a circle was added">

| | |
|---|---|
| Shapes | `path`, `line`, `polyline`, `polygon`, `rect`, `circle`, `ellipse`, and `g` around them. No `transform`, no text. |
| Lines | Only outlines count, and every color is a line. They are 8 pixels wide unless `stroke-width` says otherwise. |
| `stroke="white"` | erases |
| `fill="white"` | hides what is behind a shape, so a house can stand in front of a hill |
| `viewBox` | If the text is a whole `<svg>` with a `viewBox`, that is stretched to the size of the picture. |

Instead of SVG text, `sketch` also takes the path of an SVG or PNG file. **`strength`** says how closely the picture follows,
from 0 to 100. At 80, the lines are clearly there. Around 50, the model may improve on them.

Start with a few large and simple shapes, look at the picture, and add to them.

## Without a connection: the command line

An agent that can run programs needs no protocol. `--json` prints the line from above for every picture:

```bash
sanguine "a cozy cottage in a meadow, oil painting" --sketch house.svg --seed 7 --json
sanguine --from a-cozy-cottage-in-a-meadow-oil-painting-7.png "a cozy cottage in deep snow at night" --json
```

If something is wrong, the reason is on standard error, and the exit code is 1.
