# Portfolio v1.0.0 release readiness

`v1.0.0` is a proposed version. The owner accepted the integrated bilingual site on 2026-12-06. The site source is `a0749ca5716fe29223c298835e129a466392795b`. Finalization aligns the archive validator with the owner-approved five-project preview and closes the documentation. Publication, remote updates, tag creation and release creation require separate authorization. See the [final validation record](validation-report.md#final-release-candidate-validation).

## Publishing controls

The authenticated, read-only GitHub API reported Pages `build_type: workflow` and status `built` on 2026-12-06. Remote `main` resolved to `0ba32dd192dd16e68dfa990a625dccb7e16a0eb9`. The `github-pages` environment's sole branch policy permits `main`; its protection rules listed branch policy only. The owner authorization gate is operational and does not rely on a GitHub required-reviewer rule.

The legacy `main` root publishing source recorded during discovery is historical. With the current Actions source, merging into `main` triggers the [validation workflow](../.github/workflows/ci.yml). The [Pages workflow](../.github/workflows/pages.yml) uses manual dispatch on `main` and takes an approved 40-character commit SHA. It verifies ancestry, checks out that exact revision, validates both routes and external links, and uploads only `dist/`. Its deploy job uses the `github-pages` environment and scoped Pages and OIDC permissions. See [GitHub Pages publishing sources](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

## Proposed integration and deployment

1. With owner authorization, recheck remote `main`, Pages publishing source, environment rules, operator permissions and the latest successful deployment. Confirm the outgoing commits still use the approved GitHub noreply identity.
2. Push an approved release branch and open a pull request into `main`. Require passing validation and owner review. A merge commit preserves the reviewed implementation and documentation commits with their individual traceability. Verify privacy-safe metadata on any merge commit. If the base or integrated tree changes, revalidate the new candidate before dispatch.
3. Once the owner authorizes deployment, record the full integrated SHA on remote `main`. Manually run **Publish approved portfolio revision** on `main` with that SHA as `approved_sha`. Verify the job logs and Pages deployment status, then smoke-test both live routes, the language switch, the archive controls and the featured links.
4. Create the `v1.0.0` tag and GitHub Release only after separate approval. Release notes should describe the deployed revision.

## Rollback

The most recent verified successful Pages deployment was `16b56b38ea1d84304ff2fae3a01a4b8462dc417e`. It was reached by a successful manual workflow run and is an ancestor of the verified remote `main`. An isolated rebuild and link validation passed for the tested scope. Before deployment, reconfirm the last known good SHA and that its build and validator still succeed. If rollback is authorized, dispatch the same Pages workflow using that SHA and verify both live routes. Keep Git history intact.

The older legacy snapshot `0d66f486a6c280fd0ff1f812ca920be9bcbf62b4` predates the build scripts. Recovery to that snapshot requires a separately approved recovery revision compatible with Actions or an owner-approved restoration of branch-based publication. The legacy Pages build API describes historical branch builds and is not the source for choosing the latest Actions deployment.

## Proposed release notes

- Bilingual, static engineering portfolio with responsive layouts, sticky navigation and persistent Light and Dark themes.
- Featured project summaries link to pinned observations for K3s control-plane lease handoff and competing release approval decisions.
- Six engineering capability domains present technical stacks and practices. The professional section records anonymous roles and approved outcomes.
- The 16-project archive includes a five-project preview, accessible disclosure and category filters.
- A reproducible Python build, scoped privacy checks and an exact-revision Pages workflow support owner-approved releases.
