# विष्णुसहस्रनामस्तोत्रम् — study edition (editorial draft)

Basis: the existing 180-entry reading-edition.json created from the teacher's supplied easy-reading text and approved corrections. The original recitation and audio files are not changed.

`vs-study.json`: verse ID -> `names` (array of [restored study form, concise original English gloss]) or `context` (original English passage summary). Main stotra IDs vsn_037–vsn_143 (verses 1–107) contain 1008 draft study units, not an authoritative numbered thousand-name list. Some units contain multiple words; other words may be counted separately by a traditional commentator. Verse 108 is treated as the concluding protective verse. The other 73 entries have brief context summaries. Every entry also retains the existing editable text-segment lookup. Repeated names are preserved in their respective verses. Sanskrit readings are not silently changed by the study layer.

The name forms and glosses are editorial drafts generated from the supplied text, not quotations from Apte, Vācaspatyam, Śabdakalpadruma or traditional bhāṣyas. A few proper names or difficult forms are intentionally left as names or given only a tentative literal sense. The existing detailed curated annotations remain in annotations.json. The simple ending-based prātipadika suggestions are heuristic, not Vidyut results. No complete morphological, compound or derivational analysis is claimed for the remaining names. The existing annotations may require scholarly correction. Sanskrit name boundaries, stems and glosses should be reviewed before publication. In particular, the five unresolved textual readings at stotra 43, 78, 95 (two readings), and phalaśruti 32 remain unchanged. Review name counts and grouping separately against the chosen bhāṣya/namāvalī. No official name numbers are assigned.

External resources (not redistributed):
- https://www.ambuda.org/tools/dictionaries/ (Apte, Vācaspatyam, Śabdakalpadruma; choose dictionary and enter headword)
- https://dsal.uchicago.edu/dictionaries/apte/ (Apte)
- https://kosha.sanskrit.today/ (headword lookup)
- https://ambuda-org.github.io/vidyullekha/ (Vidyut derivation demo, not live integration)
- https://ashtadhyayi.com/ (grammar references)
- https://sanskritdocuments.org/doc_vishhnu/vishnaam.html (reference for comparison of traditional enumeration; no bulk text imported)

Verification: all 180 IDs match the supplied reading edition, 107 rows of study forms align one-to-one with their gloss arrays, the JavaScript passes Node syntax checking, and the ZIP has been checked. Browser navigation was blocked in the test environment; actual browser behavior and print preview still require a local test. The full dictionary entries, bhāṣyas and computational Vidyut are not bundled.
