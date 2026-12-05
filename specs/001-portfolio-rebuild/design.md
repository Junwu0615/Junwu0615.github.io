# Portfolio rebuild design

## Information architecture

Both routes share a header and language switcher, identity and project call to action, featured project summaries, capability cards, anonymous experience and professional outcomes, philosophy, archive and GitHub contact. Section anchors and archive IDs are stable across translations.

## Static architecture and content

A common Python standard-library renderer combines a single bilingual JSON model with a semantic HTML template. Language-independent metadata includes identifiers, figures, categories and links. CSS and a deferred vanilla JavaScript archive filter are served locally. The content is present in HTML, including when scripting is disabled. There is no backend, telemetry, remote font or client-side translation.

## Responsive and accessible interaction

Use landmarks, heading hierarchy, a skip link, visible focus, native buttons, an announced result count and readable text. Cards reflow from single to multiple columns. Colors use deep navy, muted teal and neutral surfaces. Motion is limited and reduced-motion preferences apply.

## Repository and publication

site holds the template, content and assets. scripts holds the build and validation tools, docs holds evidence and operations, and specs holds the acceptance contract. The build copies only approved public assets and renders the two routes into dist. CI has read-only permissions. The separate Pages workflow builds an owner-approved full SHA from main through a manual dispatch. The currently branch-published site requires an owner-managed migration before merge. Rollback uses an approved compatible full SHA or owner-authorized restoration of the previous branch publication source.

## Privacy and security

Use the public evidence inventory and review process for every locale. Escape text in HTML, limit outbound destinations, keep JavaScript and CSS local, avoid third-party requests, and scan the release artifact. Only the generated site is eligible for publication.
