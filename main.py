"""The fridge files a complaint, in its own cold voice.

Draft pass: midnight door-openings and ignored leftovers; the final
line should land the support-group punchline harder.
"""

import os
from pathlib import Path

# Final wording: the leftovers have feelings too, apparently.
COMPLAINT = (
    "You open me twelve times a night, stare like I'm a TV, then order takeout "
    "— the leftovers and I have started a support group."
)


def complain() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(COMPLAINT, encoding="utf-8")
    print(COMPLAINT)
    print(len(COMPLAINT))


if __name__ == "__main__":
    complain()
