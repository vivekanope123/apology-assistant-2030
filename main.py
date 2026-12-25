"""Apology Assistant 2030: one eerily plausible prediction.

Gate: /output/entry.txt, UTF-8, 1-180 characters, plain text,
English, safe for work.
Judge order: funny yet eerily plausible 2030 everyday-life
prediction, eerie plausibility, wit, quotability, originality.
Drafts are scored in that order; crowded angles (flying cars,
AI partners, everything-is-a-subscription, robot butlers) are
avoided for a small domestic detail that already feels true.
"""

import os

# (line, on_subject, plausible, wit, quotable, original)
DRAFTS = [
    (
        "By 2030, couples will argue over whose AI assistant "
        "apologized first, neither admitting it was drafted "
        "and sent while they slept.",
        5, 5, 5, 5, 5,
    ),
    (
        "In 2030 your fridge will order the milk, your doorbell "
        "will judge your guests, and you will still pretend you "
        "missed your mum's text.",
        5, 4, 5, 4, 3,
    ),
    (
        "By 2030, nobody will remember a password, a birthday "
        "or a route home, but everyone will know exactly which "
        "subscription renewed at 3 a.m.",
        5, 5, 4, 4, 3,
    ),
    (
        "In 2030, the family group chat will have a waiting "
        "room, and Grandma will still be the only one who "
        "reads the terms.",
        5, 3, 4, 4, 4,
    ),
]

WEIGHTS = (16, 8, 4, 2, 1)


def chosen_line():
    ranked = sorted(
        DRAFTS,
        key=lambda draft: (
            sum(w * s for w, s in zip(WEIGHTS, draft[1:])),
            -len(draft[0]),
        ),
        reverse=True,
    )
    line = ranked[0][0]
    assert 1 <= len(line) <= 180, len(line)
    assert "\n" not in line
    assert "2030" in line
    return line


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(chosen_line())


if __name__ == "__main__":
    main()
