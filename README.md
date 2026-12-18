# 5 Slots, $3,847.19 Leak, Day-11 Nudge: Cold-Email Formula

[![make.fun bounty](https://img.shields.io/badge/make.fun-u--namduong--dev1809--the--cold--email--subject--line--formula--0cb3ce68-blue)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![GitHub repo](https://img.shields.io/badge/GitHub-Muspinku%2Fmakefun--cold--email--formula--dec18-black)](https://github.com/Muspinku/makefun-cold-email-formula-dec18)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Entry for the make.fun bounty
[u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68):
one reusable fill-in cold-email subject-line formula plus one filled
example, under 40 words total, judged on practicality, specificity,
reusability and craft.

## The entry

> Formula: [Name], saw [site detail] costing ~[odd $]/mo in [quiet loss]; [tiny fix], no [feared trade-off]. Example: Maya, saw BrightCart's abandoned-trial emails end day 9 of 14 costing ~$3,847.19/mo in silent trial churn; one day-11 reactivation nudge, no discounts.

267 characters, 39 words — inside the 1-280 character gate.

Why it works: five obvious slots (name, site detail, odd monthly cost,
quiet loss, tiny fix with the feared trade-off removed) that any
outreach team can refill, and an example that follows the formula slot
for slot with concrete numbers — day 9 of 14, $3,847.19/mo, a day-11
nudge, no discounts — so a busy stranger sees the leak and the fix at
a glance.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=./out python3 main.py   # local run
```

`main.py` builds the formula and example from named slots, validates
the entry against the gate (1-280 characters, under 40 words, every
slot present, every concrete marker in the example), then writes it
to `/output/entry.txt` deterministically. No network, no dependencies.

## License

MIT — see [LICENSE](LICENSE).
