# Synthetic thyroid ultrasound follow-up

Eight grayscale, ultrasound-like longitudinal images from a procedural phantom. No patient data, hospital images, or third-party image assets are included. Prepared for reuse in your hackathon demo and project repository.

## Open this first

Open `preview.png`, then compare `images/S00.png` (baseline) with `images/S04.png` (follow-up). The synthetic lesion's 3D size is fixed. The baseline slice passes farther from the lesion center than the follow-up, producing a shorter measured chord. Both images are labelled longitudinal. `overlays/` shows the reference contours beside the simulated observed calipers.

## What to load into the app

- `images/`: 8 grayscale PNGs (560 x 320), without calipers or contours.
- `overlays/`: the same images with colored reference contours and observed calipers. Where visibility is intentionally impaired, the hidden contour segment is omitted from the display.
- `masks/`: binary PNGs for nodule A and B, 255 inside the object and 0 outside. Masks store simulated geometry, including geometrically defined regions that may be obscured in the input.
- `annotations.json`: per-image IDs, original pixel coordinates, image scale (0.1 mm/pixel), calipers, visibility, and simulated distances. Signed distance is positive inside, negative outside, and zero on the raster boundary. The reference calipers are based on the geometry of the selected lesion and are not a clinical annotation standard.
- `comparisons.json`: seven labeled baseline comparisons and a four-frame drift sequence. Identity and slice labels are simulator ground truth, not necessarily recoverable from the displayed pixels.

| Follow-up versus S00 | What it illustrates |
|---|---|
| S01 | Same nodule, repeat of the baseline slice |
| S02–S04 | Same nodule, slice moves closer to its center and measured chord becomes longer |
| S05 | Same nodule and slice, one caliper tip extends outside the visible margin |
| S06 | Calipers fall on nodule B, the wrong target |
| S07 | A boundary is obscured, so caliper placement cannot be judged from the rendered frame |

For the first demo, load the two PNGs and let the reviewer reveal the overlays. The masks and labels are an answer key. A workflow that uses them directly is a scripted demonstration rather than automated image analysis.

This geometric phantom is for workflow prototyping. It represents parallel offsets through a fixed 3D lesion, with simulated speckle, contrast and background changes. It does not simulate physical probe angulation, sonographic wave propagation, real tissue variability, or actual growth. It cannot establish clinical performance, infer probe angle, or support a growth decision.
