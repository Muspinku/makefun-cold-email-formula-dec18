"""Cold-email subject-line formula entry.

The formula has five fill-in slots: the recipient's name, a concrete
detail spotted on their site, the oddly precise monthly cost of that
detail, the quiet loss it causes, and a tiny fix paired with the
trade-off the recipient fears most.  A filled example follows the
formula slot for slot so a busy stranger can see the leak, the fix,
and the absence of the feared trade-off in one glance.
"""

import os
from pathlib import Path

FORMULA_SLOTS = (
    "[Name]",
    "[site detail]",
    "[odd $]",
    "[quiet loss]",
    "[tiny fix]",
    "[feared trade-off]",
)

EXAMPLE_VALUES = {
    "name": "Maya",
    "site_detail": "BrightCart's abandoned-trial emails end day 9 of 14",
    "monthly_cost": "$3,847.19",
    "quiet_loss": "silent trial churn",
    "tiny_fix": "one day-11 reactivation nudge",
    "feared_trade_off": "discounts",
}


def build_formula():
    """Return the reusable fill-in formula with its slots in order."""
    name, detail, cost, loss, fix, trade_off = FORMULA_SLOTS
    opening = f"Formula: {name}, saw {detail} costing ~{cost}/mo"
    closing = f"in {loss}; {fix}, no {trade_off}."
    return f"{opening} {closing}"


def build_example(values):
    """Fill every slot of the formula with one concrete recipient."""
    opening = (
        f"Example: {values['name']}, saw {values['site_detail']} "
        f"costing ~{values['monthly_cost']}/mo"
    )
    closing = (
        f"in {values['quiet_loss']}; {values['tiny_fix']}, "
        f"no {values['feared_trade_off']}."
    )
    return f"{opening} {closing}"


def build_entry():
    """Join the formula and its filled example into the final entry."""
    return f"{build_formula()} {build_example(EXAMPLE_VALUES)}"


def validate_entry(entry):
    """Hold the entry to the gate: 1-280 characters, under 40 words.

    The formula half must still expose every bracketed slot, and the
    example half must carry the concrete numbers that make a stranger
    stop deleting: the day-9-of-14 detail, the precise monthly leak,
    and the day-11 nudge that fixes it without discounts.
    """
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-280")
    word_count = len(entry.split())
    if word_count >= 40:
        raise ValueError(f"entry is {word_count} words, limit is under 40")
    formula_half, _, example_half = entry.partition(" Example: ")
    for slot in FORMULA_SLOTS:
        if slot not in formula_half:
            raise ValueError(f"formula is missing its {slot} slot")
    for marker in ("day 9 of 14", "$3,847.19/mo", "day-11", "no discounts"):
        if marker not in example_half:
            raise ValueError(f"example is missing {marker!r}")
    return word_count


def main():
    entry = build_entry()
    validate_entry(entry)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
