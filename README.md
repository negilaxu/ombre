# Ombre

Ombre is a small Python project that generates abstract gradient artwork. It creates a random four-color palette and blends the colors with optional noise and grain. Additional generators draw the colors as blocks, circles, or lines.

## Preview

| Gradient | Blocks |
|---|---|
| ![Gradient artwork](showcase/gradient.png) | ![Blocks artwork](showcase/blocks.png) |

| Circles | Lines |
|---|---|
| ![Circle artwork](showcase/circles.png) | ![Line artwork](showcase/lines.png) |

## Requirements

- Python 3
- Pillow
- `noise`

Install the dependencies with:

```bash
python -m pip install Pillow noise
```

## Generate artwork

Run these commands from the project root after installing the requirements.

### Generate a single image

| Command | Result |
|---|---|
| `python art.py` | One gradient at `generated_art/art.png` |
| `python blocks.py` | One block-style image at `generated_art/blocks.png` |
| `python circles.py` | One circle-style image at `generated_art/circles.png` |
| `python lines.py` | One line-style image at `generated_art/lines.png` |
| `python export.py` | A 2000 × 2000 gradient at `exports/exports.png` |
| `python mix.py` | A blend of two gradients at `mix.png` in the project root |

### Generate a batch

```bash
python ombre.py
```

This generates 10 images for each style—gradient, blocks, circles, and lines for 40 images total in `generated_art/`. The output folders are created automatically, and rerunning a command replaces images with newly generated artwork.


## Debug overlay

`Artwork` accepts `debug=True` to add a diagnostic overlay to the generated image:

```python
from art import Artwork

art = Artwork(debug=True)
art.save_to_file("debug.png")
```

> [!NOTE]
> Use this only when inspecting how an image was generated or troubleshooting its appearance. The overlay marks the four palette colors and prints the grain, noise, and noise-shift settings onto the image. It changes the image itself, so leave debugging off for clean artwork. The overlay uses `ibm-plex-mono.ttf`, which must be available from the current working directory.
>

## Project structure

```text
ombre/
├── art.py             # Base Artwork generator: palette, gradient, noise, grain
├── blocks.py          # Block-based Artwork variant
├── circles.py         # Circle-based Artwork variant
├── lines.py           # Line-based Artwork variant
├── ombre.py           # Batch-generates gradient and shape-style examples
├── export.py          # Generates a large gradient export
├── mix.py             # Blends two generated gradients
├── ibm-plex-mono.ttf  # Font used by the debug overlay
├── showcase/          # Preview images
│   ├── gradient.png
│   ├── blocks.png
│   ├── circles.png
│   └── lines.png
├── generated_art/              # Generated sample images (created at runtime)
└── exports/           # Generated large exports (created at runtime)
```
