# Contributing

Thanks for improving these skills. Keep changes small, testable, and safe for a
live canvas.

## Before opening a change

1. Create a focused branch.
2. Do not add API tokens, absolute user paths, private media, `.tldraw` project
   archives, working databases, or account screenshots.
3. Keep every skill independently installable. A skill must not depend on files
   outside its own folder at runtime.
4. Use imperative wording in `SKILL.md`; put detailed gates in `references/` and
   deterministic helpers in `scripts/`.
5. Preserve the boundary between source fidelity and editability. Do not label
   a bitmap with editable overlays as fully editable.

## Test checklist

Run:

```bash
python3 scripts/validate_skill.py skills/tldraw-create skills/tldraw-recreate
python3 scripts/check_repository.py
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/tldraw-create
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/tldraw-recreate
```

For behavior changes, also test against a disposable tldraw document:

- confirm the helper resolves the intended visible document;
- verify edits happen in the live app rather than a stale archive;
- test one text, color, and geometry edit and restore;
- verify no unknown custom-shape placeholder or script error;
- cold-reopen documents that use custom shapes or scripts;
- record what was actually tested in the pull request.

Do not run destructive tests against a user's primary board. Never publish a
real local Canvas API token or `server.json`.

## Documentation and demos

Public demo media must be original or licensed for redistribution, scrubbed of
user/account information, and reasonably compressed. Add it only under
`examples/` and update both the demo table in `README.md` and
`examples/README.md`.

## Pull requests

Explain the user problem, the changed skill behavior, validation evidence, and
any known editability or fidelity limitation. One behavior change per pull
request is preferred.
