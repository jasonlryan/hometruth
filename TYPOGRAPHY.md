# HomeTruth typography

Cabin Regular 400 for titles and sections, Cabin SemiBold 600 for short subheadings. Inter Regular 400 for text and controls, Inter SemiBold 600 for emphasis, selected states and table headers.

Use this hierarchy for the site, briefing pages, reports, investor material and partner communications. Preserve the supplied logo artwork.

| Role | Screen | Print briefing | Face |
| --- | --- | --- | --- |
| Opening title | 36–44px | 27pt | Cabin 400 |
| Page or section | 24–28px | 18pt | Cabin 400 |
| Short subheading | 18px | 12pt | Cabin 600 |
| Introduction | 16px | 11pt | Inter 400 |
| Body, links, controls and answers | 14px | 10.5pt | Inter 400 |
| Label or source | 12px | 9pt | Inter 400 |
| Key figure, table header or short emphasis | surrounding size | surrounding size | Inter 600 |

Use 1.5 line spacing for reading and 1.1–1.25 for headings. Keep long titles regular. Use emphasis sparingly. Keep input text at 16px where mobile zoom requires it. Scale slides for viewing distance while keeping this hierarchy.

Load both real weights from the included OFL files. Disable synthetic faces. Embed fonts in portable HTML and PDF. Use Cabin and Inter in editable document styles. Where email clients block fonts, use Arial or the system sans-serif fallback. Keep code monospace.

Before sharing, check the actual fonts offline, inspect narrow and wide layouts, check print pagination and confirm the PDF contains the intended fonts.

Run `python3 check_typography.py` from the documentation root before sharing. It checks every HTML file for embedded fonts, unsupported weights and forced regular text.
