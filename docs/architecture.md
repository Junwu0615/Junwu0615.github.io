# Architecture and operations

See the [baseline design](../specs/001-portfolio-rebuild/design.md), [content polish design](../specs/005-portfolio-content-polish/design.md) and [local development guide](../README.md). The Python standard-library build combines the shared template with localized strings and shared metadata, escapes HTML and copies four first-party assets. It generates English at `/` and Traditional Chinese at `/zh-TW/`, with reciprocal language links and search metadata. CI checks both routes and compares repeat-build hashes for all six files.

Local scripts restore the selected theme, measure the sticky header and update archive state. All Projects starts with five priority cards and can reveal all 16. Categories expose every matching project. Without scripts, the content and all 16 archive cards remain readable. CSP restricts styles, scripts and images to the site origin.

The manual workflow checks revision ancestry, builds and validates that exact revision, then publishes only `dist/` through the `github-pages` environment. Verify the publishing source before updating remote `main`. See the [release and rollback procedure](release-readiness.md).
