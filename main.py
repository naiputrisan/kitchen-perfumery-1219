import os

TEXT = """Black Opium-inspired kitchen perfume (about 45 ml, 15% strength)
Weigh into a clean glass bottle on a 0.1 g scale:
black coffee CO2 extract 1.5 g; vanilla absolute 1.5 g; jasmine absolute 0.8 g; orange blossom absolute 0.7 g; pear accord 0.5 g; pink pepper oil 0.3 g; patchouli oil 0.4 g; cedarwood oil 0.3 g. Fragrance total 6.0 g.
Add 34.0 g perfumer's alcohol (or 190-proof grain alcohol). Cap and shake 1 minute; if absolutes stay streaky, stand bottle in warm, not hot, water 5 minutes and shake again.
Macerate/cure 14 days in a dark cupboard, shaking daily for the first week, then rest 2 days. Decant into a spray bottle, leaving any sediment behind.
Safety: flammable - keep from flames, eyes and broken skin. Never wear undiluted. Patch-test one spray on inner elbow, wait 24 hours; do not use if itching, redness or burning occurs. Check each material's supplier skin-use limit before wearing.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
