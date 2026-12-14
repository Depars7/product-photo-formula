"""Emit the slot-based product-photo formula for the judge.

Sellers swap one bracketed slot at a time; the light and lens
slots stay fixed across a set so a storefront looks matched.
Deterministic by construction: no clock, no dice, no network.
"""

from os import environ, makedirs
from os.path import join

FORMULA = (
    "FORMULA: '[PRODUCT + material/color] on [BACKGROUND: seamless matte ___ / "
    "styled surface], [ANGLE: 45-degree hero / flat-lay / macro], lit by "
    "[LIGHT: softbox left + white bounce right / window daylight], "
    "[LENS: 85mm f/8], [STYLE: clean e-commerce, true color, one crisp "
    "shadow], centered, whole product in frame, no hands, no text, nothing "
    "stealing focus.' Change one slot at a time; keep light and lens fixed "
    "across a set so the storefront matches. EXAMPLE: 'Matte black steel "
    "bottle on seamless warm grey, 45-degree hero, softbox left + bounce "
    "right, 85mm f/8, clean e-commerce, true color, one crisp shadow, "
    "centered, whole bottle in frame, no hands, no text.'"
)


def emit() -> None:
    target_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    makedirs(target_dir, exist_ok=True)
    with open(join(target_dir, "entry.txt"), "w", encoding="utf-8") as sink:
        sink.write(FORMULA)


if __name__ == "__main__":
    emit()
