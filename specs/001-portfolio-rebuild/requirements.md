# Portfolio rebuild requirements

The owner brief authorizes the scope and local implementation. The IDs and check design below were derived from that brief.

| ID | Requirement | Acceptance criteria |
| --- | --- | --- |
| R-01 | Bilingual, static identity and navigation | AC-01: / and /zh-TW/ use en and zh-TW, equivalent sections and reciprocal canonical/alternate metadata; switcher labels are EN / ZH. |
| R-02 | Evidence-linked featured projects and verified archive | AC-02: both featured projects describe challenge, approach, scoped evidence and provide website/source links. AC-03: archive shows a finite, sourced collection with category filtering and a readable fallback. |
| R-03 | Anonymous experience and approved outcomes | AC-04: three role stages, six capability domains, philosophy, GitHub contact and identical 60→5, 180→30 and 8 outcomes are present in both locales. Education and other channels require approval or are omitted with a decision record. |
| R-04 | Professional, accessible, responsive interface | AC-05: no horizontal overflow at 320, 375, 768 and 1440px; keyboard navigation, useful focus visibility, named controls and reachable links; target WCAG 2.2 AA. |
| R-05 | Dependency-light reproducible build and privacy | AC-06: clean repeatable build, valid local and external links, assets and anchors, no network runtime dependencies. AC-07: review public claims and scan current files and artifacts for private data, secrets and legacy media or dependencies. |
| R-06 | Local branch integrity and manual deployment | AC-08: exactly the recorded baseline, work on the local feature branch with main unchanged and no remote writes. AC-09: CI validates; Pages validates and builds an explicitly approved SHA under manual dispatch, with owner-governed migration and rollback documented. |
