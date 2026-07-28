---
name: tldraw-recreate
description: >-
  Recreate an uploaded or linked reference image inside the currently open
  tldraw Offline document as source-faithful, editable shapes. Use for
  recreating, tracing, matching an image closely, pixel alignment, extracting
  exact colors, removing named screenshot borders or watermark interference,
  or turning a reference into editable PPT-ready artwork, including 复刻,
  照着画, 一模一样, 像素对齐, 颜色提取, 去除边框或水印干扰. For
  inventing a new composition, use tldraw-create.
---

# tldraw Recreate — reference image to editable canvas

Rebuild the intended picture in the user's live tldraw Offline document. Let
the reference control geometry and color. Treat editability as a required
output, not an optional cleanup step.

## Inputs

Accept:

- an uploaded or local image path;
- a web reference whose actual visual has been inspected;
- a reference image already placed on the tldraw canvas;
- an existing rough trace plus a source image.

If the image includes social-app chrome, black borders, captions, watermarks,
or unrelated surrounding content, exclude only the interference the user
names. Never silently crop meaningful source content.

## Hard rules

1. Operate on the exact live tldraw document the user is viewing. Do not infer
   the target from a similarly named archive or stale screenshot.
2. Reuse the running tldraw Offline process. Do not launch duplicate processes
   or open another copy of an already-open project.
3. Default to native editable shapes:
   - words as separate `text` shapes;
   - panels and fills as `geo` shapes;
   - strokes and contours as `line` or `draw` shapes;
   - logical sections as groups or frames.
4. Do not flatten the result to one PNG when the user asks for editable
   elements or PPT reuse.
5. Use exact sampled source colors and measured coordinates. Do not substitute
   approximate brand colors from memory.
6. Preserve unrelated shapes, scripts, dirty state, pages, and user edits.
7. A saved artifact or green script status is not visual proof. Inspect the
   live window and test editability before claiming completion.

## Start: resolve the live document

Use the bundled helper instead of hand-writing authentication commands:

```bash
python3 <skill-dir>/scripts/tldraw_api.py list
python3 <skill-dir>/scripts/tldraw_api.py workspace --name "<visible title>"
python3 <skill-dir>/scripts/tldraw_api.py status --name "<visible title>"
```

The helper reads the current Canvas API port and token from tldraw's local
`server.json`. When several documents are open, resolve by visible title and
confirm `filePath`, `documentId`, `windowId`, `lastActive`, and shape count.

Read `references/quality-gates.md` before making changes.

## Recreate workflow

### 1. Lock the intended content frame

- Inspect the original image at full resolution.
- Record pixel width, height, aspect ratio, meaningful crop, and excluded
  interference.
- Identify large regions first: background, dominant blocks, silhouettes,
  typography, icons, and fine detail.
- Record stable anchors: outer bounds, major baselines, centers, margins,
  repeated gaps, and alignment axes.
- Extract a compact palette from real pixels, including background, shadows,
  outlines, highlights, and text colors.

Do not start drawing from visual memory after one glance.

### 2. Choose the editable representation

Use this order:

1. Native tldraw shapes for PPT-ready artwork.
2. Native shapes plus editable text overlays for complex illustration.
3. A script-provided custom `ShapeUtil` only when the visual is algorithmic,
   animated, or interactive.
4. A raster layer only when the user explicitly accepts non-editable imagery.

For a hybrid result, state which parts are editable. Never describe a raster
background plus editable labels as "all elements editable."

### 3. Build from large to small

- Place an artboard-sized background at the source aspect ratio.
- Reproduce primary geometry and whitespace before detail.
- Add separate text shapes with matched size, weight, alignment, wrapping, and
  line spacing.
- Add silhouettes and contours with the fewest editable paths that preserve the
  source.
- Apply exact colors only after geometry is stable.
- Use deterministic shape IDs so reruns update instead of duplicating shapes.
- Keep all recreated shapes unlocked unless the user requests locking.

For multiple slides, give every slide an exact 16:9 frame, group its elements,
and preserve independent text editing.

### 4. Use the script workspace only when needed

Inspect first:

```bash
python3 <skill-dir>/scripts/tldraw_api.py workspace --name "<visible title>"
```

If custom shapes are required, register their util in `config.js`, create or
migrate shapes in `main.js`, and keep state in shape props so the document can
survive a rerun. Edit the reported live script directory, then require:

```bash
python3 <skill-dir>/scripts/tldraw_api.py status --name "<visible title>"
```

`state` must be `applied`, `pendingApply` must be false, and `lastApplyError`
must be null. Unknown-shape placeholders mean failure, usually because of
missing script permission or an unregistered util.

### 5. Pixel and editability loop

Repeat until important differences are gone:

1. Fit the recreated bounds in the real tldraw window.
2. Capture the actual window, not only an internal render.
3. Compare source and result at the same content crop and aspect ratio.
4. Correct crop and bounds, large geometry, alignment, palette, typography,
   silhouettes, then fine detail, in that order.
5. Query live shapes and verify text nodes, unlocked state, types, and expected
   counts.
6. Modify one text shape and one path or shape through the editor, verify the
   live result changes, then restore both.

### 6. Save and cold-check

- Distinguish the live working database from the `.tldraw` archive on disk.
- Do not assume a title-bar bullet or Save command proves the archive changed.
- Preserve SQLite WAL consistency if packaging from a working directory.
- Reopen the saved file once when custom shapes or scripts are involved.
- Confirm rendering, script status, editable shapes, and no placeholders after
  reopen.

## Delivery

Return:

- a clickable absolute path to the `.tldraw` file;
- a rendered screenshot or image of the final result;
- a short statement of what is editable;
- concrete QA performed, including live visual inspection and cold reopen when
  applicable.

Do not say "pixel perfect" or "identical" unless live comparison supports it.
