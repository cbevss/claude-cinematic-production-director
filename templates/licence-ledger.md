# Licence ledger pointer

This skill does not define its own ledger format. Keep one of these two machine-readable ledgers, so that the
neighbouring scripts can check it.

| Covers | Owner skill | Template in that skill | Check |
|---|---|---|---|
| Music tracks | music-supervision | `templates/ledger.json` (`entries` list) | `ledger.py LEDGER PROJECT` |
| Sound effects | cinematic-sound-design | `templates/sound-ledger.json` (`sounds` list) | `licence_check.py --cues CUES --ledger LEDGER` |

Fonts, footage, images, models and HDRIs have no script. Record them here.

| Asset | Type | Source address | Licence | Proof file | Territory | Expires | Attribution text | Used in shots |
|---|---|---|---|---|---|---|---|---|

Rule: an asset with an empty Licence or Proof file cell does not go into a deliverable.
