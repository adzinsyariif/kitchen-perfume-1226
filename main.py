from pathlib import Path

TEXT = """Midnight Espresso Bloom — 10g, 20% parfum
Weigh cosmetic-grade (0.01g scale):
Black coffee absolute 0.60g; vanilla oleoresin 0.55g
Jasmine absolute 0.25g; orange blossom absolute 0.20g
Patchouli essential oil 0.15g; cedarwood essential oil 0.12g
Pear fragrance oil 0.08g; pink pepper essential oil 0.05g
Perfumer's alcohol, 190-proof, 8.00g
Coffee edges vanilla: bitter roast first, warm vanilla beneath—deep gourmand, not dessert. Pear/pink pepper sparkle; florals glow; patchouli/cedar keep it dark.
Mix in amber glass: patchouli, cedar, vanilla, coffee; stir 1 min. Add jasmine, orange blossom, pear, pink pepper. Add alcohol slowly, cap, shake 30 sec.
Macerate cool/dark 14 days, shaking daily week 1; cure undisturbed 7 days. Blotter-test, filter if cloudy, rebottle.
Safety: 20% is strong—dab lightly. Patch-test inner elbow 24h; stop if red/itchy. Possible allergens: vanillin, linalool, limonene, eugenol; obey supplier IFRA limits. Avoid eyes/broken skin. Flammable; keep from heat/children."""

def main():
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEXT, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
