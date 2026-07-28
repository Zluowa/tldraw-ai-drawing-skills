# tldraw AI Drawing Skills

Two installable Codex skills for making editable work in a compatible tldraw
Offline desktop canvas:

- **`tldraw-create`** turns a brief or rough canvas sketch into an original,
  editable visual, slide, diagram, illustration, board, or interaction.
- **`tldraw-recreate`** rebuilds an uploaded or linked reference image as
  source-faithful, editable tldraw shapes.

The shared principle is simple: the rendered result should look intentional,
while the parts a user may revise remain selectable instead of being flattened
into one image.

> [!IMPORTANT]
> These skills target a compatible **tldraw Offline desktop app** that exposes
> the local Canvas API and script workspace used by `scripts/tldraw_api.py`.
> They do not add those APIs to tldraw.com or to the stock tldraw SDK. This is
> an independent community project and is not affiliated with tldraw.

## Demo

These public demos show the rendered result and the real drawing replay inside
tldraw Offline. The videos keep the app chrome visible so the workflow is
inspectable rather than presented as a flattened export.

![Editable cat illustration rebuilt from selectable tldraw brush shapes](examples/editable-cat.png)

| Demo | Asset |
| --- | --- |
| Editable cat illustration | [`editable-cat.png`](examples/editable-cat.png) |
| Cat drawing replay in tldraw Offline | [`editable-cat-process.mp4`](examples/editable-cat-process.mp4) |
| Editable portrait replay in tldraw Offline | [`editable-portrait-process.mp4`](examples/editable-portrait-process.mp4) |

The cat demo contains 946 editable brush shapes. The portrait demo contains
1,532 editable brush shapes and shows the source and reconstruction side by
side. See [`examples/README.md`](examples/README.md) for capture details and the
publishing checklist used before these files were added.

## What the skills do

### Create

`tldraw-create` resolves the exact live document, interprets a brief or selected
rough sketch, plans semantic modules, and builds a polished result in place. For
open-ended artwork it can use an image-generation pass for art direction, then
hands the approved concept to the recreate fidelity loop instead of inserting
the generated image as the deliverable.

Typical requests:

- "Turn this rough layout into an editable 16:9 slide."
- "Design an illustration from this idea, with colors I can change later."
- "Make the selected sketch into a small interactive game."

### Recreate

`tldraw-recreate` measures a supplied reference, samples its actual palette,
rebuilds large-to-small geometry, and compares the live canvas at the same crop
and scale. It excludes only user-named interference such as social UI, borders,
or watermarks.

Typical requests:

- "Recreate this image in tldraw, pixel-aligned and editable."
- "Remove the screenshot border and rebuild the slide with editable text."
- "Match these colors exactly and keep every line selectable."

## Requirements

- macOS with a compatible tldraw Offline desktop app running;
- Python 3.10 or newer;
- a Codex-compatible agent that can load local skills;
- permission to use the app's local Canvas API;
- an image-generation tool only when `tldraw-create` needs a concept pass.

The helper reads the local API port and bearer token at runtime from:

```text
~/Library/Application Support/tldraw/server.json
```

It never prints or stores that token in this repository.

## Installation

Clone or download this repository, then copy either or both self-contained skill
folders into the Codex skills directory:

```bash
cp -R skills/tldraw-create ~/.codex/skills/
cp -R skills/tldraw-recreate ~/.codex/skills/
```

Restart or reload the agent so it discovers the new skills. Invoke them
explicitly with `$tldraw-create` or `$tldraw-recreate`, or use a request that
matches their descriptions.

Each folder is independently installable. Install both for the strongest
create-to-recreate pipeline; `tldraw-create` includes a self-contained concept
fidelity loop when `tldraw-recreate` is unavailable.

```text
skills/<skill-name>/
├── SKILL.md
├── agents/openai.yaml
├── references/
└── scripts/tldraw_api.py
```

## 中文快速开始

1. 在 macOS 上启动兼容的 tldraw Offline 桌面端，并打开你真正要编辑的
   `.tldraw` 文件；不要为了不同项目重复启动多个进程。
2. 把需要的 skill 目录复制到 `~/.codex/skills/`，然后重新加载 Codex。
3. 复刻参考图时说：`使用 $tldraw-recreate，把这张图按原始构图和颜色复刻，所有文字和主要元素可编辑。`
4. 从需求或草图创作时说：`使用 $tldraw-create，把当前选中的草图做成可编辑的 16:9 页面。`
5. 交付前确认真实画布已做过文字、颜色和几何编辑测试；涉及自定义形状时，
   还要保存并冷重启一次。

这两个 skill 不会把参考图直接当作最终背景。创作模式可以先生成视觉概念，
但随后仍须按语义模块在 tldraw 中重建；严格复刻则以参考图的真实像素、裁切、
坐标和颜色为准。

## Workflow

### Original creation

1. Resolve the current tldraw document, page, selection, and target bounds.
2. Generate a concept only when the brief needs visual invention.
3. Split the approved composition into semantic modules.
4. Rebuild it with editable shapes, text, groups, or justified custom shapes.
5. Compare the live result against the approved concept when fidelity matters.
6. Edit and restore representative text, color, and geometry in the real app.
7. Save and cold-reopen documents that use scripts or custom shapes.

### Reference recreation

1. Lock the meaningful crop and named exclusions.
2. Measure anchors and sample colors from the source pixels.
3. Choose the most editable faithful representation.
4. Build background, primary geometry, typography, contours, and fine detail.
5. Compare source and live canvas at the same crop and scale, then iterate.
6. Test editing, persistence, script status, and cold reopen where applicable.

## Editability contract and limits

The skills prefer native tldraw text, geo, draw, line, group, and frame shapes.
Important strings should remain independent text shapes; meaningful objects and
color regions should remain separate semantic modules; deliverable shapes stay
unlocked unless the user asks otherwise.

There are practical boundaries:

- Dense painterly or photographic detail may require many local vector marks.
  This remains editable, but it can be heavier than a simplified illustration.
- A custom `ShapeUtil` is acceptable for algorithmic, animated, or interactive
  content only when its editable properties are documented and persisted.
- Raster layers are non-editable. They fail the all-editable contract unless
  the user explicitly accepts them.
- Font matching depends on installed fonts and tldraw text metrics.
- "Pixel perfect" is a comparison result, not a promise: the skill must show
  live, same-crop evidence before using that claim.

## Validation

Run the repository audit:

```bash
python3 scripts/validate_skill.py skills/tldraw-create skills/tldraw-recreate
python3 scripts/check_repository.py
```

The portable validator enforces the same public frontmatter and naming rules in
CI. When Codex's bundled skill creator is available, run its validator as an
additional compatibility check:

```bash
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/tldraw-create
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/tldraw-recreate
```

The repository audit checks required files, skill names, private-path patterns,
unexpected large files, and accidental project/media files inside skill folders.

## Safety and privacy

- Review the resolved document before changing or deleting canvas records.
- Preserve unrelated pages, shapes, scripts, and unsaved edits.
- Never commit Canvas API tokens, local working databases, private references,
  `.tldraw` project archives, or source media without explicit permission.
- Redact app screenshots before publishing them if they expose account or file
  information.

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md). Security-sensitive reports should
follow [`SECURITY.md`](SECURITY.md).

## License

MIT. See [`LICENSE`](LICENSE).
