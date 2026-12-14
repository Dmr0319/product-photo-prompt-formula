"""Print the product photo prompt formula and a worked example.

Swap only the bracketed slots per product; keep the fixed wording.
"""

TEMPLATE = (
    "[Product] on [surface], hero angle 45°, [key material] catching soft "
    "window light from the left, [one prop that proves scale/use], "
    "background [brand colour] seamless, shallow depth of field, crisp "
    "label readable, gentle shadow, premium e-commerce, 4:5 crop, "
    "no hands, no text overlay."
)

EXAMPLE = (
    "Matte black wireless earbuds case on wet slate, hero angle 45°, "
    "brushed aluminium hinge catching soft window light from the left, "
    "one earbud beside a coin for scale, background deep teal seamless, "
    "shallow depth of field, logo readable, gentle shadow, premium "
    "e-commerce, 4:5 crop, no hands, no text overlay."
)


def main():
    print("Template:", TEMPLATE)
    print()
    print("Example:", EXAMPLE)


if __name__ == "__main__":
    main()
