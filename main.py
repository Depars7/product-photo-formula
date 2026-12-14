"""Write the product-photo prompt formula to entry.txt.

The formula text is fixed: no input, no randomness, no network.
Running this twice produces byte-identical output.
The output directory comes from MAKEFUN_OUTPUT_DIR when set,
and defaults to /output, where the grader reads entry.txt.
"""

import os

LINE = "FORMULA: '[PRODUCT + material/color] on [BACKGROUND: seamless matte ___ / styled surface], [ANGLE: 45-degree hero / flat-lay / macro], lit by [LIGHT: softbox left + white bounce right / window daylight], [LENS: 85mm f/8], [STYLE: clean e-commerce, true color, one crisp shadow], centered, whole product in frame, no hands, no text, nothing stealing focus.' Change one slot at a time; keep light and lens fixed across a set so the storefront matches. EXAMPLE: 'Matte black steel bottle on seamless warm grey, 45-degree hero, softbox left + bounce right, 85mm f/8, clean e-commerce, true color, one crisp shadow, centered, whole bottle in frame, no hands, no text.'"


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
