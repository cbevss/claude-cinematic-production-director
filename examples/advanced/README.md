# Advanced: a 60 second multi-format campaign on a partial installation

**Demonstrates** three deliverables, paid social, brand rules and effects, planned where only the skills in
`installed.txt` exist. Every missing skill appears with the affected steps, what is lost, the fallback and the
install command, and gates that depend on it change to "by hand".

```bash
python ../../scripts/plan_production.py brief.json --assume-installed @installed.txt --out .
```

**Expected result:** 33 skills selected, 20 of them missing. To plan against real folders instead, replace
`--assume-installed` with `--skills-dir`.

**Status:** Tested with Python 3.13.14 on Windows 11. Fennel is fictional.
