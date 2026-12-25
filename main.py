"""One sentence: the text message you wish you had sent.

Candidates considered:
1. "I sat in the hospital parking lot for an hour after visiting
   hours, Dad, because I still didn't know how to say I forgave you."
   Specific and heavy, but forgiveness lines are a crowded field.
2. "I drove past your street tonight and almost knocked, but I didn't
   want the first time I said sorry to be because I was lonely."
   Honest, yet the scene stays a little abstract.
3. "I still make your soup wrong on purpose, Mom, because the day it
   tastes exactly right is the day I have to admit you're not coming
   back to fix it." One concrete kitchen ritual carrying the whole
   grief; strangers recognize it instantly.
4. "I kept your hoodie not because I miss you, but because returning
   it would mean admitting I hoped you'd ask for it back." Neat twist,
   more clever than aching.
5. "You were my emergency contact for six years and I never once told
   you that was the most romantic thing anyone has done for me."
   Warm, but it explains itself instead of living a moment.
Candidate 3 wins: a particular person, a particular pot of soup, and
the unsaid thing hiding inside an everyday act -- one sentence, no
setup, readable exactly as the text that was never sent.
"""

import os

ENTRY = (
    "I still make your soup wrong on purpose, Mom, because the day it "
    "tastes exactly right is the day I have to admit you're not coming "
    "back to fix it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
