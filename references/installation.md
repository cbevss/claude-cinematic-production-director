# Install, update and remove

## Contents

- [Choose scope and method](#choose-scope-and-method)
- [One skill, a category, everything](#one-skill-a-category-everything)
- [Windows, macOS, Linux](#windows-macos-linux)
- [Update and remove](#update-and-remove)

## Choose scope and method

| Scope | Folder | Use when |
|---|---|---|
| user | `~/.claude/skills/<name>` | you want it in every project |
| project | `<project>/.claude/skills/<name>` | the team shares it through the repository |

`collection.py install` uses `npx skills add` when `npx` exists and Node.js is 22.20 or newer, and otherwise
`git clone --depth 1`. It sets `DISABLE_TELEMETRY=1` for the CLI. It never replaces an existing folder: one from
this collection is skipped, any other is refused. `--dry-run` prints the commands.

With project scope the CLI also writes `skills-lock.json` in the project root. Skills added by `git clone` are
not in the CLI's lock file: update them with `git pull`.

A collection install creates up to 61 folders. Read the listing budget note in
`references/advanced-techniques.md` first.

## One skill, a category, everything

```bash
python "${CLAUDE_SKILL_DIR}/scripts/collection.py" install audio-mastering --dry-run
python "${CLAUDE_SKILL_DIR}/scripts/collection.py" install --category music-and-audio
python "${CLAUDE_SKILL_DIR}/scripts/collection.py" install --all
python "${CLAUDE_SKILL_DIR}/scripts/collection.py" install cinematic-lighting --scope project --project .
```

Categories: creative-direction, motion-design, 3d-production, transitions-and-demos, music-and-audio,
post-production, advanced-blender, advanced-cinematography, advanced-vfx, advanced-editing,
marketing-and-branding, master-orchestration.

Without this skill, one skill at a time:

```bash
npx skills add cbevss/claude-audio-mastering --agent claude-code --global --yes
```

## Windows, macOS, Linux

The commands are the same; only the interpreter name and the path form differ.

| System | Python | Folder when cloning by hand |
|---|---|---|
| Windows PowerShell | `python` or `py` | `"$HOME\.claude\skills\<name>"` |
| macOS | `python3` | `~/.claude/skills/<name>` |
| Linux | `python3` | `~/.claude/skills/<name>` |

If `CLAUDE_CONFIG_DIR` is set, both the script and the skills CLI use `$CLAUDE_CONFIG_DIR/skills`.

Only Windows was run here; see `references/compatibility.md`.

## Update and remove

```bash
npx skills update <name> --global
npx skills remove <name> --global --agent claude-code
```

Drop `--global` (and run in the project root) for project installs. For a cloned skill, run `git pull` in its
folder to update and delete the folder to remove it.
