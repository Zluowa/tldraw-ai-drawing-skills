# Concept fidelity loop

Use this self-contained loop when an approved generated concept must be rebuilt
faithfully and `tldraw-recreate` is not installed.

## Lock the comparison frame

- Record the concept's width, height, aspect ratio, and meaningful crop.
- Use the same aspect ratio and content bounds for the tldraw artboard.
- Identify stable anchors: centers, baselines, margins, repeated gaps, dominant
  silhouettes, and negative space.
- Sample the actual background, shadow, subject, highlight, and accent colors
  from the concept.

## Build and compare

1. Build background and primary geometry before local detail.
2. Keep every important string as native tldraw text.
3. Keep subject, environment, props, effects, and major color regions as
   separate semantic modules.
4. Fit the reconstructed bounds in the real tldraw window and capture that
   actual view.
5. Compare concept and capture at the same crop and scale.
6. Correct differences in this order: crop and bounds, large geometry,
   alignment, palette, typography, silhouette, then fine detail.
7. Repeat until no important difference remains.

## Required proof

- The concept image is absent from the deliverable as a full-scene bitmap.
- One text string, one module color, and one geometric part were edited and
  restored in the real app.
- Deliverable shapes are unlocked.
- Custom shape status is applied with no placeholder or runtime error.
- Documents using scripts or custom shapes pass a cold reopen.

Do not claim the result is identical unless the same-crop live comparison
supports that statement.
