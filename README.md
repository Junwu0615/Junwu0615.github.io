# PC (Ping-Chun) · Engineering portfolio

A bilingual static portfolio for platform engineering and software delivery. English is at / and Traditional Chinese at /zh-TW/. The project catalog, labels and translations live in site/content.json. Update its two locale values together. Shared markup is in site/page.html, with local CSS and JavaScript in site/assets.

## Local preview

From the repository root with Bash, Git and Python 3:

```sh
bash scripts/build-pages.sh
bash scripts/validate-site.sh
bash scripts/validate-site.sh --links
python3 -m http.server 8756 --bind 127.0.0.1 --directory dist
```

Open [English](http://127.0.0.1:8756/) or [Traditional Chinese](http://127.0.0.1:8756/zh-TW/). Use the HTTP server so relative assets and the content security policy behave as they do on the published site. The build emits two HTML routes, one stylesheet, two scripts and a shared avatar and favicon PNG in dist. The external check requires HTTPS access. The build has no package installation step.

## Owner acceptance

Review both routes and the EN / ZH switch in a desktop and mobile viewport. Check the anonymized role descriptions and figures, both featured-project evidence records, archive filters and destinations, the deletion inventory and the validation limitations. Review the entire working tree, including additions, before authorizing a commit.

Proposed single commit subject:

```text
feat: rebuild bilingual engineering portfolio
```

Proposed pull request title: Rebuild the bilingual engineering portfolio.

Proposed body:

> Replaces the legacy homepage with a bilingual static portfolio covering platform engineering, software delivery and selected independent work. Adds requirements, source-backed content governance, a reproducible build, validation, and a manual Pages deployment workflow. See the validation report for tested scope and open items. The owner must migrate Pages from main-root publication before merge.

## Publication and rollback

The authenticated GitHub API returned build_type legacy, source main at /, and status built during discovery. A merge to main under that mode can trigger branch-based publication. Before merging, the owner must separately authorize and perform the change to GitHub Actions as the Pages publishing source, review the github-pages environment and confirm who can dispatch and approve a deployment. Confirm the live site and migration plan before authorizing the switch. The workflow itself does not enable Pages or change the publication source.

After the workflow is on main, the owner can review CI and the exact candidate commit, authorize release, and manually run **Publish approved portfolio revision** on main with its lowercase 40-character SHA. The workflow requires that SHA to be an ancestor of main, checks out that exact commit, validates the built artifact and deploys only the resulting dist. CI has no publishing permission. Owner-only dispatch authority and any required reviewers depend on the repository and environment settings and must be verified before publication.

For an Actions-to-Actions rollback, confirm the last known good full SHA is still reachable from main and contains a compatible build and validation script. Authorize and dispatch the same workflow for that exact SHA. Verify both live routes and links afterward. The original legacy baseline is 0d66f486a6c280fd0ff1f812ca920be9bcbf62b4. It predates the Actions build and cannot be used as that workflow's input for a successful build. Restoring it requires a separately approved change restoring those files and the original main-root branch publication configuration, or a new owner-approved recovery revision built expressly for Actions. Keep Git history intact.

## Engineering records

- [Requirements](specs/001-portfolio-rebuild/requirements.md), [design](specs/001-portfolio-rebuild/design.md) and [tasks](specs/001-portfolio-rebuild/tasks.md)
- [UI enhancement requirements](specs/002-portfolio-ui-enhancement/requirements.md), [design](specs/002-portfolio-ui-enhancement/design.md) and [tasks](specs/002-portfolio-ui-enhancement/tasks.md)
- [Professional experience requirements](specs/003-professional-experience/requirements.md), [design](specs/003-professional-experience/design.md) and [tasks](specs/003-professional-experience/tasks.md)
- [Engineering presentation requirements](specs/004-engineering-presentation/requirements.md), [design](specs/004-engineering-presentation/design.md) and [tasks](specs/004-engineering-presentation/tasks.md)
- [Architecture](docs/architecture.md), [content inventory](docs/content-inventory.md), [governance](docs/content-governance.md) and [decisions](docs/decision-log.md)
- [Cleanup](docs/cleanup-report.md) and [validation and traceability](docs/validation-report.md)
