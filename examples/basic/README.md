# Basic: a 15 second app advert, 2D only

**Demonstrates** that a flat, silent-capable interface advert selects a small set of skills and nothing that needs
Blender.

```bash
python ../../scripts/plan_production.py brief.json --assume-installed all --out .
```

**Expected result:** `plan.md` and `plan.json` with 12 specialist skills, required tools FFmpeg, Node.js and
Python, and steps 16 to 18, 21, 25 to 27 and others listed as skipped. The committed files are that output.

**Status:** Tested with Python 3.13.14 on Windows 11. Larkspur is fictional.
