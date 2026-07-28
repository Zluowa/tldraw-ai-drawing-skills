# Creation quality gates

## Scope gate

- The exact live document, page, selected IDs, and target bounds are known.
- The rough sketch was measured before any deletion.
- Unrelated shapes and scripts remain unchanged.

## Design gate

- Image generation was used for open-ended visual invention, or a documented
  skip reason applies: a simple diagram or wireframe, or an approved supplied
  composition.
- The concept communicates the central action and has separable silhouettes
  suitable for semantic reconstruction.
- When the concept is the approved final look, the live canvas was compared to
  it at the same crop and scale under `tldraw-recreate` fidelity gates or the
  bundled `concept-fidelity-loop.md`; module planning was not used as permission
  to redesign the image.
- The result has a clear purpose, hierarchy, tone, and coherent visual system.
- It respects the sketch bounds or records why the bounds changed.
- Text fits; repeated spacing and alignment are stable.
- The result matches the surrounding board when appropriate.

## Editability gate

- No generated concept or other full-scene bitmap is the deliverable.
- Environment, subject, meaningful props, effects, and typography are separate
  semantic modules.
- Required text is independently editable.
- Required geometry is native and editable or exposes intentional properties.
- Shapes are unlocked unless explicitly requested otherwise.
- PPT output contains no flattened text.
- One text edit, one module recolor, and one geometry edit were performed and
  restored in the real app.

## Interaction gate

- Real canvas or DOM clicks were tested.
- Legal, illegal, completion, and reset flows behave correctly.
- State lives in shape props and survives a script rerun.
- Interaction does not steal unrelated shortcuts or pointer behavior.

## Runtime gate

- Script state is applied, with no pending or last apply error.
- No unknown custom-shape placeholders appear.
- Surrounding canvas behavior still works.
- Performance remains responsive during an interaction loop.

## Persistence and delivery gate

- On-disk package and live working state are distinguished.
- Cold reopen passes when custom shapes or scripts are used.
- Final screenshot and `.tldraw` path are delivered.
- Temporary implementation is completely removable when requested.
