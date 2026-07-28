---
name: tldraw-create
description: >-
  Create an original editable visual, slide, diagram, illustration, board, or
  interactive object in the currently open tldraw Offline canvas from a brief
  or a rough user-drawn sketch or selection. Use for creating, designing,
  drawing on canvas, turning a sketch into polished work, making a game, or
  building editable PPT compositions, including 创作, 设计, 在画布上画,
  把这个草图做成, 做成游戏, 可交互, and 可编辑 PPT. For strict
  source-image matching, use tldraw-recreate.
---

# tldraw Create — brief or rough sketch to editable work

Turn the user's idea or current tldraw drawing into an original, polished,
editable result in the same live document. Treat a rough rectangle, line grid,
note, or selected cluster as intentional spatial input.

## Inputs

Accept:

- a text brief;
- a rough drawing already on the tldraw canvas;
- selected shapes that should become a polished component;
- a request for an editable PPT page, diagram, illustration, board, or game;
- an image used only as mood inspiration rather than a clone target.

When the user asks for strict similarity to a specific image, route to
`tldraw-recreate`. When this skill generates an image concept that the user
expects to see reproduced on canvas, hand that approved concept to
`tldraw-recreate` as the strict visual source while retaining this skill's
semantic module plan. If `tldraw-recreate` is not installed, follow the bundled
`references/concept-fidelity-loop.md` instead. Treat the two skills as one
pipeline when both are available, while keeping this skill functional alone.

## Hard rules

1. Work in the exact live tldraw document and current page the user is viewing.
2. Reuse the current tldraw Offline process. Do not create one process per
   project or reopen an already-open file.
3. Treat the user's selected drawing as intentional spatial input. Measure its
   IDs, bounds, order, and relationships before replacing anything.
4. Preserve all unrelated canvas objects, scripts, pages, and dirty changes.
5. Prefer native editable shapes for illustrations, diagrams, and PPT output.
6. Use custom `ShapeUtil` components only for real interaction, animation, or
   algorithmic drawing, not merely to make a static layout faster.
7. Test the actual interaction in the real tldraw window. Helper APIs alone are
   not sufficient proof.
8. For open-ended artwork, poster, character, or illustrated-slide requests,
   use an image-generation concept pass before drawing unless the user already
   supplied an approved composition. The concept is reference material only;
   never make it the flattened deliverable.
9. Rebuild the approved concept as semantic modules. Important text, colors,
   characters, props, foreground, and background must remain separately
   selectable where a reasonable user may want to revise them.
10. Semantic editability never excuses visual drift. When the generated concept
    is the approved art direction, compare the canvas against it at the same
    crop and scale using `tldraw-recreate` quality gates, or the bundled
    `references/concept-fidelity-loop.md`, until important visual differences
    are gone.

## Start: resolve the canvas and selected sketch

```bash
python3 <skill-dir>/scripts/tldraw_api.py list
python3 <skill-dir>/scripts/tldraw_api.py workspace --name "<visible title>"
```

Query the live editor for current page, camera, selected IDs, shape records,
page bounds, shape types, locked state, and nearby objects. Confirm the intended
target before deletion or replacement.

Read `references/creation-gates.md` before changing the canvas.

## Creation workflow

### 1. Produce a visual concept when the brief needs invention

Use an available image-generation tool first for original paintings, character
scenes, posters, visual metaphors, and illustrated PPT pages. Skip this pass for
a simple diagram, wireframe, table, or an already approved composition.

When a reference subject is supplied, include it in concept generation and
preserve its recognizable identity while inventing the new scene. The prompt
must:

- state the target aspect ratio and intended use;
- establish composition, camera, palette, lighting, and emotional beat;
- favor clear, separable silhouettes and props that can become modules;
- omit important baked-in lettering, logos, and data labels;
- avoid texture noise that adds no editable meaning.

Inspect the generated concept before touching the canvas. Regenerate if the
central action, silhouette, or hierarchy does not communicate at a glance.

After approving the concept, use `references/semantic-module-plan.md` to record
the reconstruction contract before creating shapes.

### 2. Translate the concept into an edit plan

Create a semantic module inventory before drawing. At minimum distinguish:

- **environment:** background, floor or desk, window, lighting;
- **subject:** body, head, face, limbs, expression, major color regions;
- **props:** each meaningful object as its own shape cluster;
- **effects:** motion lines, spills, smoke, glow, shadows;
- **typography:** every headline, label, caption, and data string independently;
- **controls:** only when interaction is requested.

For each module, record its purpose, editable color role, rough bounds, z-order,
and whether it should move as a group. Use deterministic IDs and semantic
metadata where supported so later edits can target the module instead of its
visual position.

Preserve the concept's hierarchy, story, and visible appearance. Use the
`tldraw-recreate` fidelity loop for generated concept artwork when that skill is
installed; otherwise read and follow `references/concept-fidelity-loop.md`.
Match crop, large geometry, palette, silhouette, and fine detail while retaining
meaningful modules. Do not convert the concept image to one bitmap or one
monolithic path.

### 3. Interpret the brief at canvas altitude

Choose the output class:

- **Editable artwork:** native text, geo, draw, line, group, and frame shapes.
- **PPT composition:** exact 16:9 frames, independent text, grouped sections,
  and no flattened typography.
- **Diagram or board:** clear hierarchy, connectors, stable grouping, and
  readable zoom levels.
- **Interactive object or game:** custom shape state plus real pointer or
  keyboard behavior, while preserving the rest of the canvas.

Make reasonable design decisions without asking for choices that can be
inferred from the drawing and surrounding board.

### 4. Capture the rough drawing before replacement

- Record every target ID and exact page bounds.
- Record selection bounds, rotation, z-order, stroke and fill style, and nearby
  obstacles.
- Decide whether the sketch is a layout skeleton, visual motif, or content to
  preserve.
- Snapshot the live state before destructive replacement.
- Delete or replace only the confirmed target IDs.

When converting a sketch in place, keep the new component within the same outer
bounds unless the user asks to move or resize it.

### 5. Build an original but coherent design

- Establish purpose, audience, tone, and one memorable visual detail.
- Match the surrounding canvas when it already has a strong style.
- Use coherent spacing, typography, palette, outline weight, and corners.
- Keep primary content readable at the user's current working zoom.
- Use deterministic IDs so reruns update rather than duplicate objects.
- Keep editable content unlocked.
- Keep every PPT string independently selectable and replaceable.
- Keep important palette roles on separate shapes or semantic groups.
- Preserve intentional brush character with multiple local editable marks;
  never use the generated concept as the final background.

Avoid generic generated-design habits such as arbitrary gradients, nested
cards, decorative blobs, or oversized headings unrelated to the canvas.

### 6. Add interaction only when it earns its complexity

For a custom interactive shape:

- store persistent state in validated shape props;
- register the util in `config.js` before creating the shape;
- keep pointer targets inside the shape's real geometry;
- stop events only where controls require it;
- expose a narrow QA interface on `window` if automated testing is useful;
- remove the QA interface during script cleanup;
- support reset and terminal states where needed;
- do not interfere with unrelated keyboard shortcuts or board mechanics.

Place the component at the measured sketch bounds. When removing the original
sketch, create the replacement successfully before deleting only the recorded
IDs.

### 7. Validate in the real app

For static work:

- inspect the live window at fit and editing zoom;
- edit and restore one text string, one module color, and one geometric element;
- verify there are no overlaps, clipping errors, or unexpected locked shapes;
- verify the generated concept is absent as a flattened image shape.

For interactive work:

- click actual DOM or canvas controls, not only helper functions;
- test every state transition, invalid action, completion state, and reset;
- run one full successful flow and one edge-case flow;
- verify the surrounding canvas still responds normally;
- check script status and visible runtime errors.

Capture the final window after the component returns to its neutral state.

### 8. Persist safely

- Keep live working state and the on-disk `.tldraw` archive distinct.
- Preserve SQLite WAL consistency if packaging manually.
- Cold-reopen interactive or custom-shape documents and verify rendering.
- Do not close other projects or terminate processes unless the user asks.

## Delivery

Return:

- the absolute `.tldraw` file path;
- the final rendered screenshot or image;
- a concise description of editable elements and interactions;
- the generated concept used for art direction when that pass ran;
- the exact live-app tests performed.

If the work is temporary and the user asks to delete it after testing, remove
the component, script registration, QA globals, screenshots, and temporary
copies while preserving unrelated canvas content.
