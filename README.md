# PC (Ping-Chun) · Engineering portfolio

A bilingual static portfolio that presents platform engineering, software delivery and evidence from independent projects. English is served at `/` and Traditional Chinese at `/zh-TW/`. Both routes share a template and content model and are rendered with the Python standard library. Local CSS and JavaScript provide responsive layout, theme persistence and archive controls.

- **Platform Genesis** documents an independent K3s platform and a scoped control-plane leader re-election test.
- **AI-Driven SDLC** documents the ReleaseFlow reference application and the observed outcome of competing release decisions.

Each featured card links to its project site, repository and pinned validation record. The [content inventory](docs/content-inventory.md) explains the scope of each observation.

## Repository structure

| Path | Responsibility |
| --- | --- |
| `site/content.json` | Project catalog, locale strings and shared metadata. Update both locale values together. |
| `site/page.html`, `site/assets/` | Shared HTML template and local styles, scripts and image. |
| `scripts/` | Static build, artifact validation and optional external-link checks. |
| `specs/`, `docs/` | Requirements, design, task traceability, evidence and operations. |
| `.github/workflows/` | Validation CI and authorized manual deployment. |
| `dist/` | Ignored build output and the sole deployment artifact input. |

## Local preview

From the repository root with Bash, Git and Python 3:

```sh
bash scripts/build-pages.sh
bash scripts/validate-site.sh
bash scripts/validate-site.sh --links
python3 -m http.server 8756 --bind 127.0.0.1 --directory dist
```

Open [English](http://127.0.0.1:8756/) or [Traditional Chinese](http://127.0.0.1:8756/zh-TW/). Use the HTTP server so relative assets and the content security policy behave as they do on the published site. The build emits two HTML routes, one stylesheet, two scripts and a shared avatar and favicon PNG in dist. The external check requires HTTPS access. The build has no package installation step.

## Publication and content governance

CI builds, validates and checks reproducibility. Pages publication requires separate owner authorization and a manual dispatch for an exact commit reachable from `main`. Verify the Pages source before any push or merge that updates remote `main`. See the [release and rollback procedure](docs/release-readiness.md).

Public copy uses approved anonymous professional facts and scoped evidence from the projects. Follow [content governance](docs/content-governance.md) for localization, privacy and claim review. See the [validation report](docs/validation-report.md#final-release-candidate-validation) for tested scope and limitations.

## Engineering records

- [Requirements](specs/001-portfolio-rebuild/requirements.md), [design](specs/001-portfolio-rebuild/design.md) and [tasks](specs/001-portfolio-rebuild/tasks.md)
- [UI enhancement requirements](specs/002-portfolio-ui-enhancement/requirements.md), [design](specs/002-portfolio-ui-enhancement/design.md) and [tasks](specs/002-portfolio-ui-enhancement/tasks.md)
- [Professional experience requirements](specs/003-professional-experience/requirements.md), [design](specs/003-professional-experience/design.md) and [tasks](specs/003-professional-experience/tasks.md)
- [Engineering presentation requirements](specs/004-engineering-presentation/requirements.md), [design](specs/004-engineering-presentation/design.md) and [tasks](specs/004-engineering-presentation/tasks.md)
- [Portfolio content polish requirements](specs/005-portfolio-content-polish/requirements.md), [design](specs/005-portfolio-content-polish/design.md) and [tasks](specs/005-portfolio-content-polish/tasks.md)
- [Architecture](docs/architecture.md), [content inventory](docs/content-inventory.md), [governance](docs/content-governance.md) and [decisions](docs/decision-log.md)
- [Cleanup](docs/cleanup-report.md) and [validation and traceability](docs/validation-report.md)
