# Tasks and acceptance

| Task | Depends on | Completion evidence |
| --- | --- | --- |
| T-01 Discover and establish baseline | — | Working tree and origin inspected, safe feature branch created, public sources and Pages mode checked (AC-08, AC-09). |
| T-02 Specify scope and review content | T-01 | Requirements and design mapped; public project evidence and exclusions recorded (AC-02, AC-04, AC-07). |
| T-03 Retire old implementation | T-02 | Inventory accounts for each deleted or retained tracked path (AC-07, AC-08). |
| T-04 Build static bilingual portfolio | T-03 | Both generated routes, semantic information architecture and archive fallback (AC-01–05). |
| T-05 Implement build validation and deployment gates | T-04 | Deterministic site generation, local checks, manually dispatched approved revision and rollback documentation (AC-06–09). |
| T-06 Execute validation and review | T-05 | Record actual results, defects corrected and explicit limitations for each AC. |
| T-07 Owner acceptance | T-06 | Owner reviews the uncommitted working tree and decides on later Git or publishing actions. |

## Closure

T-01 through T-06 are complete for the implemented rebuild. AC-01 through AC-08 are traced in the [baseline validation record](../../docs/validation-report.md#traceability). AC-09 was verified by static workflow review. Live deployment and rollback execution remain NOT EVALUATED for this candidate. Later SDD iterations supersede the original catalog and presentation where documented.

For T-07, the owner accepted the current integrated site on 2026-12-06. The historical record does not establish a separate approval of the original rebuild snapshot. [Current acceptance and release status](../../docs/validation-report.md#final-release-candidate-validation).
