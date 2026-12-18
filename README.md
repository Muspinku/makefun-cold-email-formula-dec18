# 5 Slots, $3,847.19 Leak, Day-11 Nudge: Cold-Email Formula

[![make.fun · u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/Muspinku/makefun-cold-email-formula-dec18/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/Muspinku/makefun-cold-email-formula-dec18/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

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
