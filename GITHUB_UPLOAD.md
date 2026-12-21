# Putting v4.0.0-rc3 on GitHub

Repo: https://github.com/shahjalal132/vox-style-documentary-workflow

The short prompt loads `PLAYBOOK.md` from the raw link without a login, so the repo must be **public** (or the playbook supplied another way):
`https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/PLAYBOOK.md`

This is **VOX Style Video Workflow** v4.0.0-rc3: a release candidate for VideoExpress 4.0, tested on the dev server only. It replaces the earlier two-file workflow (VideoExpress 3.5).

The playbook is also published in four parts, for agents whose browser cuts the full page off. They must be online at these raw links (the `playbook/` folder on `main`):
- `https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-1-rules-intake-plan.md`
- `https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-2-look-and-narration.md`
- `https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-3-timing-images-clips.md`
- `https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-4-edit-deliver-troubleshoot.md`

After every change to `PLAYBOOK.md`, regenerate the four parts so they match it (Sections 0–2, 3–4, 5–6, 7–9, each with the generated-file header and the "END OF PART n OF 4" footer; part 4 ends with the END OF PLAYBOOK line) and upload them in the same commit.

## (a) The repo: file tree

```
vox-style-documentary-workflow/
├── README.md               ← start here (what it does, quick start)
├── SYSTEM_PROMPT.md        ← the short copy-paste prompt (loads PLAYBOOK.md from GitHub)
├── PLAYBOOK.md             ← the full instructions the AI reads from GitHub (ends with the END OF PLAYBOOK line)
├── PROMPT_COMPACT.md       ← backup version when GitHub is unreachable
├── CHATGPT_SETUP.md        ← ChatGPT routes, Full access, Project loader, where each prompt goes
├── AGENTS.md               ← tells Codex: read the instructions, run nothing, browser only
├── CLAUDE.md               ← tells Claude Code: read the instructions, run nothing, browser only
├── CHANGELOG.md
├── GITHUB_UPLOAD.md        ← this file
├── .gitignore              ← keeps media files out of the repo
├── assets/
│   └── thumbnail/          ← 1200×630 png (and optional animated gif/mp4) to be added
├── docs/
│   ├── community-entry.md  ← paste into the DualUp community page
│   └── troubleshooting.md  ← how to run it + symptom → fix
├── tools/
│   └── split_playbook.py   ← regenerates playbook/ from PLAYBOOK.md (python tools/split_playbook.py .)
├── playbook/               ← PLAYBOOK.md in four parts
│   ├── part-1-rules-intake-plan.md
│   ├── part-2-look-and-narration.md
│   ├── part-3-timing-images-clips.md
│   └── part-4-edit-deliver-troubleshoot.md
├── examples/
│   ├── README.md
│   └── the-great-stink-1858.md
└── skills/
    └── vox-style-video-workflow/
        ├── SKILL.md
        └── references/
            ├── videoexpress-ui-map.md
            ├── collage-look-and-prompts.md
            └── narration-timing-and-timeline.md
```

## (b) Upload steps

1. Review the diff against the current `main`.
2. Copy the files above into the repo, commit with a message that names the version (for example `v4.0.0-rc3: ...`) and push to `main`.
3. Check that the five raw links (PLAYBOOK.md and the four parts) open without login and that each ends with its end marker.
4. Test the short prompt in a fresh chat on the dev server (or production once verified).
5. Add the thumbnail under `assets/thumbnail/` and fill the community page from `docs/community-entry.md`.
