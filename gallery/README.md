# Gallery

All drawn by Sanguine. Under each picture is its recipe: start `sanguine`, paste the line, and you get the same picture,
pixel for pixel. The recipes are also inside the files, so `sanguine --check gallery` draws them all again and compares.

<img src="a-red-fox-in-the-snow-7.png" width="512" alt="a red fox in the snow">

```
sanguine1 seed=7 512x512 a red fox in the snow
```

<img src="a-lighthouse-on-a-cliff-in-a-thunderstorm-oil-painting-3.png" width="512" alt="a lighthouse on a cliff in a thunderstorm, oil painting">

```
sanguine1 seed=3 512x512 a lighthouse on a cliff in a thunderstorm, oil painting
```

<img src="a-closeup-picture-of-an-old-man-standing-in-the-rain-42.png" width="512" alt="a close-up picture of an old man standing in the rain">

```
sanguine1 seed=42 512x512 a close-up picture of an old man standing in the rain
```

<img src="a-cozy-wooden-cabin-by-a-mountain-lake-at-night-stars-warm-5.png" width="512" alt="a cozy wooden cabin by a mountain lake at night, stars, warm light in the windows">

```
sanguine1 seed=5 512x512 a cozy wooden cabin by a mountain lake at night, stars, warm light in the windows
```

<img src="a-hummingbird-drinking-from-a-red-flower-macro-photo-4.png" width="512" alt="a hummingbird drinking from a red flower, macro photo">

```
sanguine1 seed=4 512x512 a hummingbird drinking from a red flower, macro photo
```

<img src="a-futuristic-city-street-at-night-in-the-rain-neon-signs-8.png" width="512" alt="a futuristic city street at night in the rain, neon signs, reflections">

```
sanguine1 seed=8 512x512 a futuristic city street at night in the rain, neon signs, reflections
```

<img src="an-astronaut-riding-a-horse-on-mars-cinematic-11.png" width="512" alt="an astronaut riding a horse on mars, cinematic">

```
sanguine1 seed=11 512x512 an astronaut riding a horse on mars, cinematic
```

<img src="fantasy-landscape-with-floating-islands-and-waterfalls-epic-9-768x512.png" width="768" alt="fantasy landscape with floating islands and waterfalls, epic, detailed">

```
sanguine1 seed=9 768x512 fantasy landscape with floating islands and waterfalls, epic, detailed
```

<img src="red-chalk-drawing-of-a-mountain-landscape-with-trees-and-a-2-1920x640.png" width="850" alt="red chalk drawing of a mountain landscape with trees and a river, sanguine on aged paper, renaissance study">

```
sanguine1 seed=2 1920x640 red chalk drawing of a mountain landscape with trees and a river, sanguine on aged paper, renaissance study
```

<img src="a-cozy-cottage-in-deep-snow-at-night-oil-painting-7.png" width="512" alt="a cozy cottage in deep snow at night, oil painting">

This one follows a drawing, a house and a moon made of a few lines. The drawing does not fit into a line, but it is inside
the file. Go on from there with other words:

```bash
sanguine --from gallery/a-cozy-cottage-in-deep-snow-at-night-oil-painting-7.png a cozy cottage in a meadow, oil painting
```
