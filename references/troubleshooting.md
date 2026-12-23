# Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `brief.x: unknown key` | Misspelt field | Compare with `templates/brief.schema.json` |
| `duration_seconds is N but a deliverable runs M` | Longest deliverable not reflected | Set `duration_seconds` to the longest |
| Plan lists every skill as missing | Skills installed somewhere the scan does not read (plugin, `--add-dir`, other config folder) | Pass `--skills-dir`, or set `CLAUDE_CONFIG_DIR` as Claude Code has it |
| `--skills-dir does not exist` | Wrong path | Point at the folder that contains the skill folders, not at one skill |
| `status` shows `foreign folder` | Same name, not this collection, or an edited `name` | Inspect before moving; the installer will not overwrite |
| `status` shows `version differs` | Catalogue and installed copy are of different releases | `npx skills update <name>`, or update the director |
| `npx with Node.js 22.20 or newer is not available` | Old or absent Node | Upgrade Node, or `--method git` |
| Install `failed` with exit code from git | Repository not reachable or folder left behind | Run `check_links.py --only <name>`; remove a partial folder |
| `doctor` misses Blender that is installed | Non-standard location | Set `BLENDER` to the executable |
| `doctor` misses FFmpeg | Not on `PATH` | Add it, or set `FFMPEG` and `FFPROBE` |
| `doctor` reports a package missing that you have | Scripts would run with another interpreter | `--python <that interpreter>` |
| A specialist is never picked automatically | Its description was dropped from the listing | Call `/name`; see the listing budget in `references/advanced-techniques.md` |
| Demo: `missing skill: X` | Required specialist not installed | Run the printed install command |
| Demo: `is installed but has no scripts/...` | Old copy of that skill | `npx skills update X --global` |
| `build_catalogue.py --check` exits 1 | Data edited without regenerating | Run `build_catalogue.py` and commit the pages |
