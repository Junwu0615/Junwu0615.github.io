# Validation and review

Validation date: 2026-12-06 (Asia/Taipei). Local working tree on feat/portfolio-rebuild based on 0d66f486a6c280fd0ff1f812ca920be9bcbf62b4. Both main and origin/main resolved to that SHA. The validation scope is the proposed working tree and generated site.

## Validation records

Each row records the failure scenario, objective, scope, situation, action, metrics, pass criteria, evidence, observation, risk assessment, result, limitation, and validation disposition.

| Failure Scenario | Objective and Scope | Situation and Action | Metrics and Pass Criteria | Evidence and Observation | Risk Assessment and Limitation | Result and Validation |
| --- | --- | --- | --- | --- | --- | --- |
| Incomplete or variable public artifact | Build both HTML routes and only their required assets | Run bash scripts/build-pages.sh, move the first dist out of the output path, rebuild, compare file SHA-256 hashes | Four files, identical outputs on both runs | All hashes matched. English HTML 15,497 bytes, Chinese HTML 15,038 bytes, CSS 9,331 bytes and JS 938 bytes. | Hosting response time and layout shift depend on the client and host. Lighthouse was NOT EVALUATED. | PASS |
| Broken routes, anchors, assets or unequal locale content | Check generated HTML and browser HTTP serving | Run bash scripts/validate-site.sh --links and load both routes via Python loopback HTTP | EN and ZH routes and correct canonical, alternate, switch and resource paths. Both include two projects, six domains, three role stages, seven archive cards and equivalent outcomes. | Static parity, anchors and local files passed. Both routes and both local assets returned HTTP 200 in browser tests. | Copy equivalence was also reviewed manually. Technical categories were translated with shared IDs and destinations. | PASS |
| Stale external evidence or links | Check source, project sites, evidence URLs and archive revisions | Run bash scripts/validate-site.sh --links and check pinned archive README URLs over HTTPS | 15 portfolio destinations return HTTP 200 and the linked AC-08 fragment resolves. Seven pinned archive READMEs are retrievable. | All destinations and pinned READMEs passed. Compare the [content inventory](content-inventory.md). | Future availability and external claims can change. The external projects' validation runs were NOT EVALUATED independently. | PASS |
| Mobile overflow, inert keyboard controls or unusable fallback | Review responsive behavior and key flows on both routes | Chrome Headless Shell 158.0.8127.107 through DevTools Protocol. Set viewport widths, send keyboard input, block the site's JS and inspect desktop and mobile captures. | At widths 320, 375, 768 and 1440px no horizontal overflow. Tab reaches a visible skip link; Enter moves focus to main, activates filters and changes locale. Without JS seven cards remain. | All eight viewport cases passed. Backend and data categories showed one and two cards, respectively. Filter status updated and focus moved between native buttons. Traditional Chinese rendering was reviewed with the host's Microsoft JhengHei fonts made available to the test browser. | Other engines, physical mobile devices, and assistive-technology announcements were NOT EVALUATED. | PASS |
| Low contrast or malformed accessible structure | Check rendered text colors, semantic markup and automated WCAG rules | Run automated structure checks, browser computed contrast checks and axe-core 4.14.1 with WCAG A/AA tags through WCAG 2.2 at 375 and 1440px | No violations in selected axe rules. At least 4.5:1 for measured text pairs. Manually check axe's unresolved items. | Zero axe violations and 27 passing rules at each locale/width pair. Minimum measured text contrast was 6.06:1. Axe marked two decorative arrows incomplete. Their computed color pairs yield 11.40:1 and 6.06:1. | Full WCAG 2.2 AA conformance and screen reader behavior are NOT EVALUATED. | PASS for tested scope |
| Private content, external runtime calls or legacy dependencies | Review release files and current repository source | Run local validator, inspect both rendered locales and inspect the cleanup inventory | No credential pattern findings, no private contact or network identifiers in the generated artifact, and only the allowlisted local assets are eligible for publication. | Four allowlisted artifacts, local CSS/JS only, no copied résumé, named employer or named customer in the pages. Current additions were checked against source evidence. | Pattern scanning is partial by nature. Past history, local Git configuration and linked sites are outside the artifact scan. The owner-provided outcomes have no approved public corroboration. | PASS for tested scope |
| Wrong branch or unauthorized Git changes | Confirm baseline and scope against Git | Review git status --short, git diff --check, current tracked delta, untracked file contents, and HEAD/main/origin/main comparison | Feature branch from current fetched main. Main unchanged, additions and deletions limited to portfolio scope, index clear. | 13 expected deletions, one retained file updated, 21 new files. Ignored IDE files were left in place. | The previously configured local origin contained a credential. It was not used to fetch. That local credential requires owner rotation. | PASS for rebuild scope |
| Accidental publication or non-reproducible rollback | Inspect workflow authorization and exact revision mechanics | Run actionlint 1.7.12 and Bash syntax checks, inspect the authenticated Pages API response and documented rollback | CI has read-only permissions. Explicit manual input, ancestry check, exact SHA checkout, validation and environment-scoped deploy. | Both workflow definitions pass actionlint. GitHub reported legacy main-root publishing. The README places owner-authorized source migration before merge and documents compatible-SHA and legacy rollback paths. | Live Actions behavior, environment authorization, migration and rollback execution are NOT EVALUATED. | PASS for static workflow review. Owner gate PLANNED. |

## Traceability

| Requirement | Acceptance | Implementation | Evidence |
| --- | --- | --- | --- |
| R-01 | AC-01 | site/page.html, site/content.json, scripts/build_site.py | Route, metadata and parity checks, browser locale navigation |
| R-02 | AC-02 | site/content.json, docs/content-inventory.md | 15 link checks, both project evidence sources |
| R-02 | AC-03 | site/content.json, site/assets/js/site.js | Seven pinned READMEs, filter and no-JS checks |
| R-03 | AC-04 | site/content.json, docs/content-governance.md | Locale parity, approved values and bilingual review |
| R-04 | AC-05 | site/page.html, site/assets/css/site.css, site/assets/js/site.js | Eight viewport cases, keyboard checks, contrast and axe |
| R-05 | AC-06 | scripts/build-pages.sh, scripts/build_site.py, scripts/validate_site.py | Clean build hash comparison and asset/anchor/resource checks |
| R-05 | AC-07 | scripts/validate_site.py, docs/cleanup-report.md | Privacy review, current tree scan and artifact inventory |
| R-06 | AC-08 | docs/cleanup-report.md, README.md | Fetch baseline, branch and index checks, verified diff scope |
| R-06 | AC-09 | .github/workflows/ci.yml, .github/workflows/pages.yml, README.md | Workflow lint, authenticated Pages mode inspection and rollback review |

## Quality review disposition

- Corrected the archive link for the renamed Airflow repository. The seven public descriptions stay within the corresponding README evidence.
- Separated the Platform Genesis document revision from its unstated execution revision. The ReleaseFlow evidence preserves the local demo execution SHA, HTTP status and unchanged state criteria.
- Added distinct accessible names for repeated project link labels and visually reviewed Traditional Chinese with a compatible system font. The test browser and accessibility tools are local QA only.
- Confirmed release and deployment metrics remain in the anonymous professional section. Education and additional contact links are deferred.
- The remaining publication, full accessibility and performance decisions belong to owner acceptance. No workflow run, configuration change or deployment occurred.

## UI enhancement validation

Validated on 2026-12-06 (Asia/Taipei). Scope is the unstaged UI enhancement on feat/portfolio-rebuild. HEAD was already the owner-requested baseline commit 691d9168df0ef8f6a36211058149ec5c4c7fc6fd with subject `feat(portfolio): establish bilingual engineering portfolio baseline`. The initial WSL working tree and index were clean. The parent, main and origin/main resolved to 0d66f486a6c280fd0ff1f812ca920be9bcbf62b4. Baseline build, existing validator and diff checks passed. The existing commit contains a personal mail-provider address in author and committer metadata. Git metadata privacy is FAIL for a candidate intended for publication. The local origin credential is outside the release artifact and was not used. The baseline and repository configuration were retained.

### Browser matrix

Chrome Headless Shell 159.0.8154.6 via Playwright 1.65.3, served over loopback HTTP. Each case checked width, sticky position, all six navigation targets, back-to-top, reduced-motion mode, keyboard skip and focus, theme actions and persistence across reload and both language switches, asset loading, three approved contact destinations, archive counts, text contrast and same-origin requests. Viewport height was 760 pixels except at 1440 pixels, where it was 900.

| Locale and theme | 320 px | 375 px | 768 px | 1440 px | Minimum measured text contrast |
| --- | --- | --- | --- | --- | --- |
| EN Light | PASS | PASS | PASS | PASS | 6.06:1 |
| EN Dark | PASS | PASS | PASS | PASS | 8.80:1 |
| ZH Light | PASS | PASS | PASS | PASS | 6.06:1 |
| ZH Dark | PASS | PASS | PASS | PASS | 8.80:1 |

Sixteen full-page PNGs, eight viewport previews, browser output and artifact SHA-256 hashes are in the local `portfolio-ui-evidence.zip` review bundle. Desktop EN Light and mobile ZH Dark previews were visually inspected. At 375 and 1440 pixels, axe-core 4.10.3 returned zero violations and 29 passing rules in each of eight locale/theme cases using WCAG 2.0–2.2 A/AA tags. It marked two decorative contrast items incomplete. Direct computed checks of those arrows measured 11.40:1 and 6.06:1 in Light, and 9.75:1 and 9.81:1 in Dark. Full WCAG conformance, screen reader use, physical mobile devices and other browser engines are NOT EVALUATED.

### Enhancement traceability

| Requirement | Acceptance | Result and evidence |
| --- | --- | --- |
| UI-01 | AC-01, AC-02, AC-03 | PASS. Header stays at viewport top and all six targets are visible below it. Default smooth scrolling and reduced-motion fallback confirmed. Keyboard skip moves focus to main. Static deep links work at 320 and 1440 pixels in both locales with scripting disabled. |
| UI-02 | AC-04 | PASS. Only the wordmark shows the name. Baseline comparison confirmed the headline, introduction, calls to action, title, and SEO metadata. |
| UI-03 | AC-05, AC-06 | PASS. The public GitHub PNG loads beside the wordmark and resolves as the favicon on both routes. Source and generated bytes match. The PNG contains only IHDR, IDAT and IEND chunks. See the [content inventory](content-inventory.md#public-identity-and-contact-channels). |
| UI-04 | AC-07 | PASS for the bilingual authored block and exact owner-approved links. GitHub and Cake profile destinations verified. LinkedIn independent verification is NOT EVALUATED because the anonymous request returned HTTP 999. GitHub lists no public social accounts for corroboration. |
| UI-05 | AC-08, AC-09, AC-13 | PASS for the tested viewports. Light preserves the baseline palette and layout outside the requested header, hero and contact changes. Dark tokens cover all sections and passed the browser contrast checks above. |
| UI-05 | AC-10, AC-11, AC-12 | PASS. Light is the default. Dark survived reload and locale navigation. Both locale actions exposed accessible names and visible keyboard focus. With blocked storage, switching worked for the current page and reload returned to Light. |
| Shared | AC-14 | PASS. Keyboard-activated backend and data filters show one and two cards, respectively. All seven cards return when clearing the filter or disabling JavaScript. Existing content, archive destinations and quantitative evidence matched the baseline. |
| Shared | AC-15 | PASS. CSP matched the baseline, local artifact allowlist passed, and tested pages issued no external runtime requests. Both generated routes passed the personal-data scan and contain only the owner-approved contact channels. |
| Shared | AC-16 | PASS. `bash scripts/build-pages.sh` and `bash scripts/validate-site.sh` passed. A second build in a clean source copy produced the same six artifact hashes. The optional external check passed for 16 destinations and reported LinkedIn as NOT EVALUATED. |
| Shared | AC-17 | PASS. Baseline SHA, main and origin/main remained at the recorded revisions. The enhancement is unstaged and uncommitted. The historical 001 specifications and publication workflow files match HEAD. Owner review is PLANNED. |


## Engineering archive update validation

Validated on 2026-12-06 (Asia/Taipei) for the uncommitted archive update on feat/portfolio-rebuild at ff5d908bed34d1fe07c8374f7cdfc2a0459ea550. Scope includes the shared archive catalog, domain labels and evidence records. Other fields in the bilingual content model matched HEAD.

| Traceability | Check | Evidence |
| --- | --- | --- |
| R-02 / AC-03, UI-01 / AC-02, shared / AC-14 | PASS | 16 distinct cards. All seven domain filters returned the expected counts in both locales. Security 1, Machine Learning 2, AI / LLM 2, Infrastructure & DevOps 3, Backend 4, Data Visualization 1, Web Crawler 3. Keyboard activation, selected state and result count were checked. All 16 cards remained visible with scripting disabled. |
| R-02 / AC-03, R-05 / AC-07 | PASS | Reviewed ten new README sources and the two already listed repositories that moved categories. Airflow-End-To-End-Dev resolved to Airflow-E2E-DevEnv. Airflow and One-Click-Database-Deployment each appeared once in Infrastructure & DevOps. Ansible-Deploy-To-Edge was absent in both locales. See the [content inventory](content-inventory.md#archive). Project execution and maturity are NOT EVALUATED. |
| R-04 / AC-05, UI-05 / AC-13 | PASS | Chromium 159.0.8154.6 showed no horizontal overflow in 16 cases across EN and ZH, Light and Dark, and 320, 375, 768 and 1440 pixels. No-JavaScript fallback passed at 320 pixels in both locales. |
| R-05 / AC-06, shared / AC-15–16 | PASS | Build and validator passed. All 16 archive destinations and nine other outbound destinations passed the optional HTTPS check. LinkedIn again returned HTTP 999 and remains NOT EVALUATED. |


## Owner identity and contact layout follow-up

Validated on 2026-12-06 (Asia/Taipei). Scope is the uncommitted validator and evidence update on feat/portfolio-rebuild at f91d2902d8b47933d4af927092b98944dbe622c5. The owner confirmed the latest layout with PC in the wordmark, GitHub in the hero, and LinkedIn and Cake in the contact footer.

- PASS for AC-04. Both routes pass the identity check using parsed body text and the wordmark label. A duplicate standalone PC in a temporary generated artifact was rejected.
- PASS for AC-07 in the owner-confirmed layout. An extra GitHub link inserted in the footer of a temporary artifact was rejected even though GitHub remained an approved outbound destination.
- PASS for AC-16. Build and site validation passed. The optional link check passed for 25 destinations. LinkedIn returned HTTP 999 and is NOT EVALUATED for external reachability.


## Professional experience validation

Validation date: 2026-12-06 (Asia/Taipei). The local working tree is based on main at `0ba32dd192dd16e68dfa990a625dccb7e16a0eb9` with a clean starting tree and an equal local origin/main reference. The candidate changes the bilingual experience model, shared section rendering and styles, site validator, README, content records and [iteration 003 specifications](../specs/003-professional-experience/requirements.md).

| Acceptance | Method and observation | Result |
| --- | --- | --- |
| PE-01, PE-03 | Reviewed the generated English and Traditional Chinese text against the owner brief and inventory. Both routes rendered the same three stages in career order, with actual titles, equivalent contributions and 6/7/7 stack entries. The content and artifact review found no employer or client names, internal identifiers or sensitive details in the changed content. | PASS |
| PE-02, PE-03 | The validator found all five values in order in both routes. Reviewed 60 → 5 minutes (91.7%), 180 → 30 minutes (83.3%), TB-scale processing, 100+ enterprise DAG workflows and eight production automation systems. The scale and workflow descriptions match the owner-approved processing and operational scope. The figures are owner-provided and lack an approved independent public source. | PASS |
| PE-04 | Chromium Headless Shell 159.0.8154.6 over loopback HTTP. All 16 combinations of two locales, Light and Dark and 320/375/768/1440 CSS pixels displayed three stages and five outcomes with no horizontal overflow. The timeline and outcomes stacked on narrow screens and appeared side by side at 768 and 1440 pixels. Section text contrast measured at least 6.06:1. Reviewed section captures at mobile and desktop sizes. | PASS |
| PE-04 | Keyboard skip links and theme switching, persistence after reload and language changes, all six navigation links, and all archive filters passed in the browser matrix. Four JavaScript-disabled cases kept the content and archive visible. Theme switching worked with blocked storage in both locales. No browser errors or runtime requests outside loopback were observed. | PASS |
| PE-04, PE-05 | Ran `bash scripts/build-pages.sh` and `bash scripts/validate-site.sh`. The validator passed routes, local links, anchors, bilingual parity, privacy and runtime-resource checks. The baseline validator had failed on the tracked LICENSE path. The updated validator admits the root LICENSE as text and scans it for secrets under the existing rules. | PASS |
| PE-04, PE-05 | A second build produced byte-identical SHA-256 hashes for all six files. Both generated HTML documents matched the baseline byte for byte outside the Experience section. `git diff --check` passed. | PASS |
| PE-05 | Ran `bash scripts/validate-site.sh --links`. Twenty-five destinations passed, including Cake. LinkedIn rejected automated validation with HTTP 999. | 25 PASS, 1 NOT EVALUATED |

Generated HTML SHA-256:

- `dist/index.html` — `cc5e1ad67d69c70479c50f8ba50596501a53d9000a4c82c4407e3de25b69a48b`
- `dist/zh-TW/index.html` — `ef1dc71e395cdb1c8b23d4ed81c54b0c684aed1294e7b834a9600c967e645ed4`

Browser checks covered Chromium emulated viewports. Physical devices and other browser engines were outside the executed matrix. Human acceptance is pending for the uncommitted local candidate.

## Engineering presentation validation

Validated on 2026-12-06 (Asia/Taipei) against `39081ccbfb995a64c251abc6def56b0d195fe235` (`feat(portfolio): enhance professional experience and quantified outcomes`). Discovery confirmed clean `main` with no staged changes and a local tracking reference one commit behind. Validation covers the unstaged candidate, its three new specification files and the six generated artifacts.

| Requirement | Acceptance | Implementation and evidence | Result |
| --- | --- | --- | --- |
| EP-01 | AC-01 | The shared renderer and hero CSS show two accent-colored U+00D7 connectors per track in 16 Chromium cases. Accessibility snapshots omit the glyphs and retain the three list items per track. Both locale strings match the brief. | PASS |
| EP-02 | AC-02 | Both cards show the primary website and secondary repository buttons, with the supporting link inside the evidence description. Both locales retain the original destinations. The desktop and tablet primary buttons align, and Tab reaches all six featured links with visible focus below the sticky header. | PASS |
| EP-03 | AC-03 | All six original bilingual summaries and both labeled tag lists render correctly. Shared terms produce identical tag membership. The [content inventory](content-inventory.md#engineering-capability-tags-2026-12-06-asiataipei) maps the tags to independent projects and approved professional scope. | PASS |
| Shared | AC-04 | Chromium Headless Shell 159.0.8154.6 passed EN and ZH, Light and Dark, and 320/375/768/1440 CSS pixels. No horizontal overflow. The minimum measured contrast across the changed elements was 6.06:1 in Light and 8.69:1 in Dark. Theme persistence across reload and locale switches, keyboard-operated archive filtering, and both script-free routes passed. No browser errors or off-origin runtime requests were observed. | PASS |
| Shared | AC-04–05 | `bash scripts/build-pages.sh`, `bash scripts/validate-site.sh` and `git diff --check` passed. The second build matched all six artifact hashes. HTML comparison against freshly rendered HEAD matched byte for byte outside the focus figure, featured section and capabilities section. The featured records, archive and contact data, JavaScript and shared PNG matched HEAD. The unchanged head markup and site validator cover the CSP and local-resource checks. | PASS |
| EP-02, Shared | AC-02, AC-04 | `bash scripts/validate-site.sh --links` passed 25 destinations, including all featured project sites, repositories and evidence links. LinkedIn returned HTTP 999 to automated verification. | 25 PASS, 1 NOT EVALUATED |

Generated HTML SHA-256:

- `dist/index.html` — `407b6f2e775ca900243f82c85de24e49dd8309b7d50155d4a98541aac6467cf8`
- `dist/zh-TW/index.html` — `3d2fb0df3430fedd48c9022dd3115c3ba22b64b78a5970d7f2eade634a5121d9`

The local evidence directory `/tmp/portfolio-engineering-cc0GwG/` contains `results.txt`, `artifact-sha256.txt` and 12 PNG captures of the three affected components at representative locale, theme and width combinations. The browser checks used emulated viewports. Other browser engines, physical devices, screen reader behavior and independent project test execution are NOT EVALUATED. Human acceptance is pending.

## Portfolio content polish validation

Scope is the uncommitted working tree on local `main` at baseline `2eff6f02d364d23b47c1352581594e6f4b0d091f`. The origin matched the owner-specified repository. Discovery found a clean working tree and index. The candidate covers the bilingual content, template, renderer, local styles and archive script, validator, content inventory, validation report and the [005 requirements, design and tasks](../specs/005-portfolio-content-polish/tasks.md).

| Requirement | Observed evidence | Status |
| --- | --- | --- |
| CP-01 | Reviewed both rendered locales against the brief and the pinned documents. Verified the Tier 6 Leader Re-election scenario's five-second lease handoff and scoped API observation. Scenario 03 Table 04 records approval HTTP 200, rejection HTTP 409 with `invalid_state`, and final GET HTTP 200 with `Approved`. The inventory documents the in-memory setup, unverified server-side overlap and supporting automated tests. The two pinned GitHub fragments resolved. All six featured actions were visible and keyboard reachable. Challenge, approach, tags and website and repository destinations matched HEAD. | PASS |
| CP-02 | All six capability records matched HEAD. The browser found six stack lists with tinted terms and six inline practice lists without item borders, with decorative middots omitted from accessibility snapshots. At sampled elements across the changed sections, the minimum measured text contrast was 6.06:1 in Light and 8.80:1 in Dark. Both locales rendered without horizontal overflow. | PASS |
| CP-03 | In both locales, All Projects initially displayed the approved eight projects in order. Space expanded the archive to 16, and Enter collapsed it to the same eight. Each of the seven category filters displayed all matching items. Transitions from expanded All Projects to a category, between categories and back to collapsed All Projects kept visible cards, count, labels and ARIA state in sync. Tab visited exactly the visible project links for the tested states. With JavaScript disabled, both 320px routes displayed all 16 cards. The 16 archive content records matched HEAD. | PASS |
| Regression | Chromium Headless Shell 159.0.8154.6 over loopback HTTP passed all 16 combinations of EN and ZH, Light and Dark, and 320, 375, 768 and 1440 CSS pixels. The host's Traditional Chinese fonts were available to Chromium. The browser checks covered navigation, keyboard skip and focus, theme persistence across reload and locale navigation, CTA destinations, overflow and local-only requests. Inspected representative desktop and mobile captures of the changed sections. | PASS |
| Regression | `bash scripts/build-pages.sh`, `bash scripts/validate-site.sh` and `git diff --check` passed. A repeat build matched all six artifact hashes. Rendered HTML matched HEAD outside Featured Projects, Capabilities and Archive. The theme script and avatar matched HEAD byte for byte. The validator checked artifact scope, CSP, parity, anchors, privacy and runtime resources. | PASS |
| CP-01 and Regression | `bash scripts/validate-site.sh --links` passed 25 destinations, including both pinned evidence fragments. LinkedIn returned HTTP 999 to automated verification. | 25 PASS, 1 NOT EVALUATED |

Browser results, artifact hashes and 12 captures are in `/tmp/portfolio-polish-vwofj_ht/`. Physical devices, other browser engines, screen reader behavior, full WCAG conformance and independent re-execution of the two projects' tests are NOT EVALUATED. Human acceptance is pending.

## Final release candidate validation

On 2026-12-06 (Asia/Taipei), the owner accepted the current bilingual site and explicitly confirmed its five-project archive preview. The preceding polish record is historical and describes the earlier eight-project working tree. Review started from a clean local `main` at `a0749ca5716fe29223c298835e129a466392795b`; the accepted site was already committed. The first finalization build revealed that this commit had five priority cards while the validator still expected eight. The static check failed in English before link checks ran. The owner authorized the five-project specification and validator alignment, which is recorded in `d8ff4aa771a86361b02df7de636f401b06b52ceb`. The site source and generated bytes remained those of the five-project candidate.

| Scope | Observed evidence | Status |
| --- | --- | --- |
| Build and artifact | Build and local validator passed. Two builds matched all six SHA-256 hashes. The four assets and two HTML pages also matched the five-project candidate before the validator change. The validator checked SEO and locale metadata, local assets and anchors, content parity, allowed runtime resources, CSP and artifact privacy. | PASS |
| CP-01 | Both locales displayed the scoped evidence, and both pinned GitHub anchors resolved. The six featured links were visible and keyboard reachable. The website and repository actions, challenge, approach and tags match the committed baseline before the polish iteration. | PASS |
| CP-02 | Six capability domains retained their summaries and supported terms. Chromium verified tinted stack tags, wrapping unbordered practices, semantic lists and decorative separators omitted from accessibility snapshots. The lowest sampled contrast was 6.06:1 in Light and 8.80:1 in Dark. | PASS |
| CP-03 | Both locales displayed the five approved priority cards in order. Keyboard expansion showed all 16 and collapse restored the five. All seven categories, transitions between categories, reset on returning to All Projects, result counts and ARIA state passed. Tab reached only visible cards. With scripting disabled, both routes displayed all 16. | PASS |
| Browser regression | Chromium Headless Shell 159.0.8154.6 passed EN and ZH, Light and Dark, and 320, 375, 768 and 1440px. Sticky positioning, section anchor offsets, the skip link, focus, CTAs, language switching, theme persistence, no horizontal overflow and same-origin requests were checked. The host's Traditional Chinese fonts were used. | PASS |
| External destinations | The external validator passed 25 destinations, including both pinned evidence fragments and the Cake profile. LinkedIn returned HTTP 999. | 25 PASS, 1 NOT EVALUATED |
| Release workflow and rollback | Both workflow files matched remote `main`. Local Bash syntax and pinned action commit checks passed. Read-only API checks confirmed Actions publishing and a `main` environment branch policy. The most recent successful deployment, `16b56b38ea1d84304ff2fae3a01a4b8462dc417e`, is reachable from remote `main`; its isolated build and link check passed for the tested scope. Candidate deployment and live rollback were outside this authorization. | PASS for static review and local rollback build; candidate deployment and live rollback NOT EVALUATED |
| Privacy and outgoing history | Repository-local and effective author and committer emails use the approved GitHub noreply identity. The outgoing feature revisions used that identity and their tracked snapshots and commit messages passed credential pattern checks. The prior private-identity commit identified in the UI validation history is outside the candidate's ancestry. The configured origin fetch and push URLs match the credential-free repository URL. Earlier credential rotation was not independently verified. | PASS for tested candidate scope; historical rotation NOT EVALUATED |

The [release procedure](release-readiness.md) records the observed Pages source, approval boundary and proposed integration, deployment and rollback. Local browser results, screenshots and artifact hashes are in `/tmp/portfolio-polish-lt8cb1aq/`. Other browser engines, physical devices, screen reader behavior, full WCAG conformance, and independent re-execution of the featured projects' tests remain NOT EVALUATED. No separate tracked AI session records were found.

## Social image validation

Validated on 2026-12-10 (Asia/Taipei) against local working-tree changes to the validator and this record, based on `d928a3b91435a4ea1fdc092b8def3747b84562b0`. The cover was already part of the build. Before the fix, build passed and validation rejected `site/assets/images/og-cover.png` as an unexpected file type.

| Requirements | Observed evidence | Status |
| --- | --- | --- |
| [AC-01](../specs/001-portfolio-rebuild/requirements.md) | The local validator confirmed one `og:image`, `og:image:type`, and `twitter:image` with the expected same-origin cover URL and PNG type on each route. A temporary copy missing `twitter:image` failed validation for each locale. | PASS for image metadata |
| [AC-06 and AC-07](../specs/001-portfolio-rebuild/requirements.md) | `bash scripts/build-pages.sh` and `bash scripts/validate-site.sh` passed. The generated 1734 × 907 cover matched its source byte for byte. Temporary copies with a modified output and a truncated source were both rejected. The text privacy scan and the 96 × 96 avatar check passed. | PASS for the local artifact checks |

PNG checks cover the header, dimensions, end marker, and byte equality. Full image decoding, external link reachability, deployed asset availability, and rendered social previews were not evaluated. The Traditional Chinese route still declares the English homepage and `en_US` in `og:url` and `og:locale`.
