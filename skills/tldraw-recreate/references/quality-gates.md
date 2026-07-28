# Recreate quality gates

All relevant gates must pass before delivery.

## Target gate

- The exact live document and page were resolved from the running app.
- The reference path is the one supplied by the user.
- Named interference such as borders or social-app chrome is excluded.
- Unrelated canvas content remains intact.

## Fidelity gate

- Output aspect ratio equals the intended source crop.
- Primary bounds, centers, baselines, repeated spacing, and negative space align.
- Dominant colors are sampled from source pixels and used as exact values.
- Typography matches placement, wrapping, scale, alignment, and hierarchy.
- The final result was compared as an image at the same crop and scale.

## Editability gate

- Every required word is a real editable text shape.
- Required lines, contours, panels, and icons are individual editable shapes or
  documented custom-shape properties.
- Shapes are unlocked unless requested otherwise.
- One text edit and one geometry edit were tested and restored.
- A raster-only result fails this gate.

## Runtime gate

- No script or runtime error is visible.
- Custom shape utilities are registered before their records load.
- Script status is applied with no pending change or last apply error.
- No unknown-shape or unavailable placeholder is visible.

## Persistence gate

- Live state and the on-disk `.tldraw` package are not conflated.
- Reopen succeeds when scripts or custom shapes are used.
- Shape counts, types, and editable state remain correct after reopen.

## Delivery gate

- Final `.tldraw` path is reported.
- Final screenshot is rendered in the response.
- Editable and non-editable portions are stated accurately.
