# Stale docs/decisions extraction manifest — agent-skills (2026-12-20)

Unique = blob SHA absent from default branch tree, hash-deduped across stale docs/plan/research/audit/review branches. Docs copied byte-identical; instruction files inert-renamed; secret-scan hits excluded (hash only).

- Source branches: 4
- Unique doc blobs: 7; copied: 7; excluded: 0
- Unique non-doc blobs held by hash only (count): 2

## Source branches (tips)
- `docs/art-direction-quality-20261104` @ `1dc6df54e3d9985a43b4b8c861066ba8a6834a5e`
- `docs/gradientdeck-reference-catalog-20261106` @ `57aaa51e81e58d896c5315ae4e51d6d127696042`
- `docs/repo-context-ci-canary` @ `33f3a6a24d6edc027b1eb8620a3c2fe9587ba8ba`
- `research/free-ai-provider-matrix-2026-11-05` @ `dc0aeb800b6b779b1a88964827ff944f98d83706`

## Blobs
| blob sha | size | status | copied path | occurrences (branch:path) |
|---|---:|---|---|---|
| `51f7ec95de2d1aa715cc378c2a5058d3d3e89ed7` | 4971 | copied | `analysis/legacy/stale-docs-20261220/AGENTS.md.inert.txt` | docs/art-direction-quality-20261104:AGENTS.md; research/free-ai-provider-matrix-2026-11-05:AGENTS.md |
| `61444951e71e9db73c58465a99b1a6874f5c03d6` | 6384 | copied | `analysis/legacy/stale-docs-20261220/AGENTS.md.inert__61444951.txt` | docs/gradientdeck-reference-catalog-20261106:AGENTS.md |
| `07dbf4f64dc2e45f94ab3429f0113db7f1651d9f` | 4360 | copied | `analysis/legacy/stale-docs-20261220/AGENTS.md.inert__07dbf4f6.txt` | docs/repo-context-ci-canary:AGENTS.md |
| `af6e1dfe5b797a9c2c1e9214f8c0e6038055729c` | 11505 | copied | `analysis/legacy/stale-docs-20261220/art-direction-quality/SKILL.md` | docs/art-direction-quality-20261104:art-direction-quality/SKILL.md; research/free-ai-provider-matrix-2026-11-05:art-direction-quality/SKILL.md |
| `8e32c7bd6abf44dbc07c44144063d08857f7f7be` | 2834 | copied | `analysis/legacy/stale-docs-20261220/research/free-ai-provider-assessment-2026-11-05.md` | research/free-ai-provider-matrix-2026-11-05:research/free-ai-provider-assessment-2026-11-05.md |
| `70811fd51079a250876814847c0c23e00a637ad7` | 6834 | copied | `analysis/legacy/stale-docs-20261220/research/free-ai-provider-conversation-inventory-2026-11-06.md` | research/free-ai-provider-matrix-2026-11-05:research/free-ai-provider-conversation-inventory-2026-11-06.md |
| `3b98a25e493a2919cfde029ab465153a6535a86d` | 7955 | copied | `analysis/legacy/stale-docs-20261220/research/free-ai-provider-local-agent-implementation-brief-2026-11-06.md` | research/free-ai-provider-matrix-2026-11-05:research/free-ai-provider-local-agent-implementation-brief-2026-11-06.md |

> Sanitized successor to PR #23 (2026-12-23): absolute home paths redacted , internal hostname redacted. Blob hashes above are source provenance; sanitized files differ where redacted.
