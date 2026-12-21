# One sentence: the single best upgrade for a packet of instant
# noodles. An egg yolk plus chili crisp, stirred through off the
# heat so the yolk emulsifies instead of scrambling -- glossy,
# fiery, rich, and genuinely how a home cook levels a packet up
# in thirty seconds. One sentence, inside the 180-char gate.
import os

LINE = (
    "Stir a raw egg yolk and a spoon of chili crisp through the "
    "just-drained noodles off the heat: they turn glossy, fiery "
    "and rich enough to silence a ramen chef."
)


def write_entry():
    # MAKEFUN_OUTPUT_DIR is where the grader collects entry.txt.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    assert len(LINE) <= 180, "sentence must fit the 180-char gate"
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The gate caps the sentence at 180 characters; this is 158.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    write_entry()
