"""One text message from an empty coffee mug at 3 PM.

Draft candidates:
1. hey, it is your mug, I have been empty since 11 and I would like a refill please.
2. hey, it is me, your mug, currently holding nothing but resentment.
3. urgent: your mug has been dry all afternoon and is considering becoming a pen holder.

The second and third candidates have the strongest voice, so the revision
will try to combine them.

Revision: the draft was only the resentment gag with no plea and no
deadline. The final text adds how long the mug has been empty, a second
image (the faint ring of despair), an explicit 3pm refill demand, and
the pen-holder threat as the closing punchline, so it reads like a real
passive-aggressive text rather than a single joke fragment.
"""

import os
from pathlib import Path

LINE = (
    "hey, it's your mug. empty since 11, holding nothing but resentment "
    "and a faint ring of despair. 3pm refill, or I become a pen holder."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
