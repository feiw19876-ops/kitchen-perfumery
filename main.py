"""Midnight Coffee-Vanilla — a 30 g, 15% kitchen perfume."""

FORMULA_G = {
    "pink pepper": 0.25,
    "pear": 0.8,
    "orange": 0.5,
    "jasmine": 0.4,
    "coffee": 0.9,
    "vanilla": 1.1,
    "patchouli": 0.35,
    "cedar": 0.4,
    "alcohol": 25.3,
}


def main():
    total = sum(FORMULA_G.values())
    print("Midnight Coffee-Vanilla")
    for name, grams in FORMULA_G.items():
        print(f"{name:12s} {grams:5.2f} g  {grams / total * 100:5.2f}%")
    print(f"{'total':12s} {total:5.2f} g")
    print("Blend, macerate 4 weeks, rest 2 more weeks, then patch-test on skin.")


if __name__ == "__main__":
    main()
