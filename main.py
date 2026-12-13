import os

RECIPE = """Mademoiselle at Home (30 ml spray)
You need: a 30 ml spray bottle, 25 ml perfumer's alcohol (or 190-proof vodka), a funnel, essential/fragrance oils.
1. Base first, into the bottle: 6 drops patchouli, 3 vetiver, 5 vanilla, 6 white musk. Swirl 10 seconds.
2. Heart next: 8 drops rose, 6 jasmine, 4 lychee. Swirl again.
3. Sparkle last: 10 drops bergamot, 8 sweet orange — added last so the citrus stays bright, not buried.
4. Top up with alcohol, cap, shake hard 30 seconds.
5. Rest in a dark cupboard 48 hours, shaking daily. One spray per wrist: orange-bergamot opens, rose-jasmine blooms, patchouli-musk lasts all evening.
Too sharp? +2 vanilla. Too soft? +2 bergamot. Patch-test first."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(RECIPE + "\n")
