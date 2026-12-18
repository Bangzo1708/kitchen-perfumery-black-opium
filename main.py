"""Kitchen Perfumery entrypoint.

Writes a single beginner DIY perfume recipe (max 1000 characters),
inspired by the publicly listed Black Opium notes, to /output/entry.txt.
Standard library only; deterministic output.
"""

import os

ENTRY_TEXT = """Kitchen Perfumery: Black Opium-Inspired Recipe (10 g spray, 15% concentrate)
Weigh into a clean glass bottle, base first: patchouli oil 0.10 g, cedarwood oil 0.05 g, vanilla absolute 0.40 g; then jasmine absolute 0.20 g, orange blossom absolute 0.15 g, pear accord 0.10 g; finally black coffee absolute/CO2 0.45 g and pink pepper oil 0.05 g. Add 8.50 g perfumer's alcohol (or 190-proof ethanol). Cap and shake 1 minute until blended.
Use a 0.01 g scale for the small amounts. Maceration: label with the date, store cool and dark for 3 weeks, shaking daily during week 1. Rest 48 hours, then filter through a coffee filter if cloudy and rebottle.
Safety: patch test a dab on the inner elbow and wait 24 hours; do not use if irritation occurs. Check every material against its supplier's IFRA limit before scaling up. Keep away from eyes and flame; never ingest. This is a beginner interpretation of the published notes, not the original formula.
"""


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
