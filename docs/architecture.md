# Architecture and operations

See the [design](../specs/001-portfolio-rebuild/design.md) and [operations guide](../README.md). The build reads one locale-independent content model with two translations, escapes HTML, copies the first-party assets and generates the two routes. Only dist is the deployment input. Browser behavior consists of optional archive filtering. Rendering and static checks require Bash and Python 3. CI checks both routes and compares clean build hashes.

The deployment path starts with an owner-authorized settings migration followed by an approved revision on main. The manual workflow checks revision ancestry, builds and verifies that revision, then deploys its artifact using the github-pages environment. Inspect the existing branch publishing behavior before merging any reconstruction work.
