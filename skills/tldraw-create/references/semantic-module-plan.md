# Semantic module plan

Use this short contract after an image concept is approved and before creating
tldraw shapes. It prevents a visually attractive concept from becoming an
uneditable bitmap or arbitrary pile of paths.

## Canvas

- purpose: artwork, slide, poster, diagram, or interactive object
- aspect and outer bounds
- visual hierarchy and focal point
- concept image path, for reference only and never as the deliverable

## Modules

For every meaningful module, record:

| Field | Meaning |
| --- | --- |
| `id` | Stable semantic name used in deterministic shape IDs |
| `role` | Environment, subject, prop, effect, typography, or control |
| `bounds` | Rough x, y, width, and height in the target canvas |
| `z` | Order relative to nearby modules |
| `paletteRole` | Background, subject base, highlight, accent, warning, etc. |
| `group` | Whether its children should move or recolor together |
| `editableParts` | Shapes or strings users are likely to revise |

## Reconstruction rules

- Create environment, subject, props, effects, and typography separately.
- Use native tldraw text for every important string; never bake words into an
  image or decorative path.
- Keep major color regions separate so module recoloring does not repaint
  unrelated content.
- Prefer several local editable marks over one full-scene path.
- Group only semantically related children and preserve access to their parts.
- The approved concept may sit outside the canvas during work, but the final
  deliverable must contain zero full-scene concept-image shapes.
- For generated artwork, run the `tldraw-recreate` comparison loop after module
  reconstruction when available; otherwise use the bundled
  `concept-fidelity-loop.md`. Every module must add up to the approved concept
  instead of merely expressing the same idea in another visual style.

## Required editability smoke

1. Replace and restore one native text string.
2. Recolor and restore one semantic module.
3. Move or resize and restore one geometric module.
4. Select one module through an actual canvas click.
5. Verify all deliverable shapes are unlocked and no flattened concept image is
   present.
