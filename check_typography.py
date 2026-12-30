"""Run with python3 check_typography.py before sharing HTML briefings."""
from pathlib import Path
import re
import sys

errors = []
root = Path(__file__).resolve().parent
for page in root.rglob("*.html"):
    source = page.read_text(encoding="utf-8")
    for name in ("Cabin", "Inter"):
        for weight in ("400", "600"):
            pattern = rf"@font-face\s*\{{[^}}]*font-family:\s*{name};[^}}]*data:font/woff2[^}}]*font-weight:\s*{weight}\b"
            if not re.search(pattern, source):
                errors.append(f"{page.name} needs embedded {name} {weight}")
    if re.search(r"gill[ -]?sans|font-weight:\s*(?:bold|[789]00|400\s*!important)", source, re.I):
        errors.append(f"{page.name} uses a retired type rule")
if errors:
    sys.exit("\n".join(errors))
print("HomeTruth HTML font checks passed.")
