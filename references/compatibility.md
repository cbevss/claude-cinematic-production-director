# Compatibility

Statuses: `Tested` (run for version 1.0.0), `Documented, not tested`, `Conceptual`.

| Item | Status | Detail |
|---|---|---|
| Windows 11, Python 3.13.14 | Tested | planner, collection utility, manifest, catalogue builder, demonstration, tests |
| macOS | Documented, not tested | paths for Blender and browsers in `doctor` come from their usual install locations |
| Linux | Documented, not tested | CI is configured to run the validator and tests on Ubuntu; it had not run when this was written |
| Python 3.10 to 3.12 | Documented, not tested | `build_catalogue.py` needs 3.10 for `sys.stdlib_module_names` |
| `collection.py install` with npx | Tested | skills CLI 1.12.2, Node.js 26.15.1, project scope, one skill |
| `collection.py install --method git` | Tested | git 2.56.1, project scope, one skill |
| User-scope install | Documented, not tested | dry run only, to leave the machine's skills untouched |
| `doctor` | Tested | detected Python, Node.js, npx, git, Blender 5.3.1, a browser; FFmpeg reported missing when off `PATH` |
| `validate`, `status`, `list`, `overrides` | Tested | against installed copies of the collection |
| `check_links.py` | Tested | all 60 specialist addresses answered 200; this repository's own did not exist yet when it was run |
| End-to-end demonstration | Tested | 11 installed specialists, FFmpeg 9.1, Pillow 13.0.0 |
| `file` hand-offs | Tested | run with each producer's output; see `references/dependency-map.md` |
| `media` and `manual` hand-offs | mixed | the Checked column says which were run |
| Claude Code skill behaviour (locations, budgets, compaction) | Documented, not tested | from the documentation for the 2.1 series |
| Plugin, claude.ai-synced and `--add-dir` skills | Conceptual | not scanned by the installed-state check |
