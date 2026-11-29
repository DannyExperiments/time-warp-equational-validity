# Worked certificate guide

Open [explore.html](explore.html) locally and step through the threshold comparisons, or play [guide.gif](guide.gif). The last scene compares the different tails of identity and a warp that jumps to ω at 1. The note on the other four scenes follows the worked example in the manuscript.

Run `python3 -IB figures/make_guide.py` from the root using Python with Pillow. The built-in font paths are for macOS. To substitute other fonts, set `TW_GUIDE_REGULAR` and `TW_GUIDE_BOLD` to the desired TrueType files. The HTML output is generated from the same five scenes as the GIF.

## Rotating coordinate model

The model illustrates Q3564; see the repo proof for the argument. The height 5 is a display symbol for ω only on the Hits ω lane. Lanes 0, 1, and 2 are categorical.

The HTML viewer is offline and embeds its coordinate data. The GIF is a full 48-frame azimuth rotation. Both use orthographic projection and the same numerical unit on every axis. Categorical and schematic axes are identified in the viewer. The point and edge coordinates and legend are in rotate-model.json.

To regenerate both files from this directory with Python and Pillow:

    python3 render_rotate.py --font '/path/to/Regular.ttf' --bold '/path/to/Bold.ttf'

Use a regular font with Greek and mathematical glyphs. Alternate fonts may change GIF bytes.
