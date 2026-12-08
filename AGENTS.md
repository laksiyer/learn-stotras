# Learn Stotras — repository instructions

## First priority: reliable teaching and listening
Students depend on the published recordings. Preserve working behavior; use small changes, test locally, and never publish without explicit approval. Do not rewrite the playback engine for cosmetic changes. Keep existing verse IDs, audio filenames, order, JSON schemas and paths intact. Do not overwrite, regenerate, rename or remove recordings. Keep backup files intact. Never commit diagnostic archives or private material.

## Playback contract
- Blank practice set starts at the selected verse and continues in order; explicit practice set overrides it. Preserve existing numeric positions and ID semantics.
- Chapter selection, previous/next, and current verse must remain synchronized. Respect full-only and pair-only recordings.
- Repeat settings control practice only. Full pārāyaṇam plays every full recording once from the beginning; no practice repetitions. Do not silently skip missing full recordings.
- Stop must cancel outstanding sequences. Preserve speed and pronunciation recording/comparison features.
- During audio playback, show only its corresponding pāda, half or full verse. Display the existing reading edition for full pārāyaṇam when available; use stable verse IDs and canonical fallback. Do not change audio sequencing to implement display changes. Preserve script selection; prevent stale asynchronous renders.

## Editorial policy
Preserve the original Sanskrit, practice splits, traditional reading and sulabhapāṭha as distinct sources. Never silently change readings, sandhi, verse numbering, meanings, grammar or bhāṣya. Use existing reviewed data, not invented text. Keep Sanskrit headings and straightforward learner-friendly controls. Keep reader, study, grammar, script selection and print functionality intact. No unnecessary libraries or major redesigns.

## Release gate
Before publishing: test selected VS-1, VS-50 and final verse; explicit range; pāda/pair/full repeats; manual segment playback; stop/restart; full pārāyaṇam with repeat sliders above one; chapter changes; full-only and pair-only entries; script changes; recording and A/B comparison; reader and grammar links; mobile layout. Verify actual audio, not merely JavaScript syntax. Test Gītā and Amarakośa as well as Vishnu Sahasranāma. Record test results and limitations; do not claim unperformed tests. Use a separate local preview and review the git diff. Do not commit or push without the user's approval.
