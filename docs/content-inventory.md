# Content inventory

Public evidence was inspected during the rebuild and the owner-approved archive update on 2026-12-06. The archive describes documented implementations and experiments. Project maturity remains unassessed. Project tests were not rerun for this portfolio.

## Owner-approved professional content

The brief establishes identity, positioning and three anonymous role stages. It authorizes release preparation from 60 to 5 minutes (91.7%), deployment execution from 180 to 30 minutes (83.3%), and eight developed and deployed ETL and crawling systems. These owner-provided figures have no approved public source artifact. The calculation is (before − after) / before. No operational scope, guarantee, organization or baseline method is inferred. The owner also approved the public platforms listed below. Education remains omitted.

### Professional experience enhancement (2026-12-06, Asia/Taipei)

The owner’s Professional Experience & Outcomes Enhancement brief is the source for the three titles, contributions and stacks in [the bilingual content model](../site/content.json), and for the two added outcomes. See the [iteration requirements](../specs/003-professional-experience/requirements.md) and [validation](validation-report.md#professional-experience-validation).

| Claim | Approved public scope |
| --- | --- |
| Data Scientist | ETL and data acquisition with retries, structured logging, real-time alerting and failure recovery. Docker standardization for development and deployment. |
| Full Stack Engineer | Led GitLab CI/CD and automated delivery adoption. Built real-time pipelines, dashboards and infrastructure management tooling. |
| Data Platform Engineer | Redesigned processing with object storage and streaming. Contributed to lifecycle management, platform migration and idempotent development standards, and designed reusable automation components. |
| TB-scale processing | Data volume scale for the object storage and streaming architecture. Measured performance and exact volume are outside the approved scope. |
| 100+ enterprise DAG workflows | Lifecycle management and execution optimization scope. Individual authorship and exact counts are outside the approved scope. |

The original delivery and automation figures remain owner-provided. Employer and client identities, internal identifiers and implementation details remain private.

## Public identity and contact channels

| Item | Source and verification (2026-12-06, Asia/Taipei) |
| --- | --- |
| Avatar and favicon | [GitHub profile](https://github.com/Junwu0615) and [public API](https://api.github.com/users/Junwu0615) identify account Junwu0615 and its avatar at user ID 74244029. The [96-pixel PNG](https://avatars.githubusercontent.com/u/74244029?s=96) returned HTTP 200 and is stored at site/assets/images/github-avatar.png with SHA-256 d2e8dbb2aec575872660959bc4f6c2db3ebe7bcc775c23a363b76e9675b6e3cf. The same unmodified PNG serves both uses from the site origin. The owner's [published site](https://junwu0615.github.io/) returned HTTP 200 during reference review. |
| GitHub | [Junwu0615 public profile](https://github.com/Junwu0615). The profile and API match the supplied handle. |
| LinkedIn | [Owner-confirmed URL](https://www.linkedin.com/in/pc-wu-16a1602a7/). The unauthenticated request returned HTTP 999. Independent identity verification is NOT EVALUATED. |
| Cake | [Owner-confirmed profile](https://www.cake.me/me/Ping-Chun-Wu) returned HTTP 200 and publicly identifies PC Wu. |

The GitHub public social accounts endpoint returned an empty list and provided no corroboration for LinkedIn or Cake. The latest owner-approved layout places GitHub in the hero and LinkedIn and Cake in the contact footer.

## Featured engineering projects

| Project | Source and wording boundary |
| --- | --- |
| Platform Genesis | The [pinned README](https://github.com/Junwu0615/Platform-Genesis/blob/41ed0065ca1c873a8e0e865190640cf1e09e0657/README.md) documents the independent platform. In the [Tier 6 Leader Re-election scenario](https://github.com/Junwu0615/Platform-Genesis/blob/41ed0065ca1c873a8e0e865190640cf1e09e0657/docs/K8s-Resiliency-Availability-Validation.md#tier-6--control-plane-ha), the operator took a control-plane leader offline in a self-hosted three-control-plane-node K3s HA environment with embedded dqlite quorum and a Keepalived VIP. The component lease handoff took five seconds and the monitored API access path showed no interruption within the test window. The verdict was PASS. Total cluster recovery time and broader availability are outside the recorded observation. The pinned SHA identifies the report. |
| AI-Driven SDLC | The [pinned README](https://github.com/Junwu0615/AI-Driven-SDLC/blob/8df8be4889ca20ae0d8a8789a478ce0b8e201273/README.md) describes ReleaseFlow. In the owner-observed [Scenario 03 demo](https://github.com/Junwu0615/AI-Driven-SDLC/blob/a0432560bb92846ccc6758dcde1a68c2639d51c3/docs/demo/README.md#v-scenario-03--concurrent-decisions), approval returned HTTP 200, rejection returned HTTP 409 with `invalid_state`, and the final GET returned HTTP 200 with the approved snapshot. All five recorded HTTP operations passed. The local demo used process-local in-memory storage. Server-side request overlap was unverified in the demo. The separate HTTP and repository concurrency tests referenced in Scenario 03 provide supporting evidence within that implementation's scope. |

## Archive

| Current repository and reviewed README | Published scope |
| --- | --- |
| [Airflow-E2E-DevEnv](https://github.com/Junwu0615/Airflow-E2E-DevEnv/blob/8680f15d4b0ea36697289edf9b9d187328565235/README.md) | Airflow and Docker dev environment, sample DAG workflow. Historical alias Airflow-End-To-End-Dev resolves to the current repository. The owner placed it in Infrastructure & DevOps. |
| [Docker-Registry-Server](https://github.com/Junwu0615/Docker-Registry-Server/blob/83f2d02f83d7861b81e084c3cdc98342d8b6e001/README.md) | Registry setup and push/pull documentation. |
| [One-Click-Database-Deployment](https://github.com/Junwu0615/One-Click-Database-Deployment/blob/880063be25adf64113a106d68d7704d95ad485fb/README.md) | Container-based relational and NoSQL database recipes and volume backups, filed under Infrastructure & DevOps. |
| [RESTful-API-FastAPI](https://github.com/Junwu0615/RESTful-API-FastAPI/blob/4127e87df1611f250fa4265de410113ffe8147d9/README.md) | Example CRUD, SQLite, Swagger and container instructions. |
| [RAG-With-LangChain-And-FAISS](https://github.com/Junwu0615/RAG-With-LangChain-And-FAISS/blob/208659f9bf5846b0ad6890cb3320f55cf4006e3d/README.md) | Documented RAG examples and vector retrieval. |
| [LCII-Rec-Model](https://github.com/Junwu0615/LCII-Rec-Model/blob/829068ec13553980920227ef031d8fefd7f941e1/README.md) | Recommendation experiment, preprocessing and reproduction commands. |
| [My-Win-Apps](https://github.com/Junwu0615/My-Win-Apps/blob/5bd483816a3cf3661c6b838f519c9bd2d3e031c4/README.md) | Windows workstation setup automation and security configuration guides. |
| [NVDA-Price-Stock-Prediction](https://github.com/Junwu0615/NVDA-Price-Stock-Prediction/blob/cda0b4bd8d7630debc7ae329db4396c9a7f3e7d6/README.md) | Experimental closing-price estimation. Predictive performance is unverified. |
| [PC-Bot-With-GenAI](https://github.com/Junwu0615/PC-Bot-With-GenAI/blob/2b52a27d05c9227fdee383dbfbbf923a0c4c2931/README.md) | LINE bot integration with generative AI services and documented container deployment. |
| [CAED](https://github.com/Junwu0615/CAED/blob/21ee6d64411672981c64ff362c44ab087563309d/README.md) | Job-listing collection with Airflow, PostgreSQL and ELK. |
| [Database-Template](https://github.com/Junwu0615/Database-Template/blob/3e078380d5c9d65511cecb3e4849620a34fe9cab/README.md) | ORM-style Python template for SQL Server models and operations. |
| [Forex-Get-Quotes](https://github.com/Junwu0615/Forex-Get-Quotes/blob/41e067be68172aa99df31e542b8476042a7c65fb/README.md) | Scheduled foreign exchange quote collection packaged for Docker. |
| [Using-Streamlit-Create-Dashboard](https://github.com/Junwu0615/Using-Streamlit-Create-Dashboard/blob/c9b6cc64b5f2de306a3701d57a45534a2bd6bbc2/README.md) | Interactive dashboard example using Streamlit and Plotly. |
| [Crawler-Keywords-And-Use-LineBot](https://github.com/Junwu0615/Crawler-Keywords-And-Use-LineBot/blob/c2ff16865a828caba7882a1fbc0ea847dc2ea9a7/README.md) | Documented PTT keyword search through a LINE bot. Planned features are outside the card scope. |
| [Downloads-YouTube-To-MP3-4](https://github.com/Junwu0615/Downloads-YouTube-To-MP3-4/blob/15b5a4e52c6061a89912bbdc36af2b6a2d81f1d9/README.md) | Documented Python command-line utility for YouTube audio or video. Availability and format output were not tested. |
| [LeetCode-Record-Sharing-Method](https://github.com/Junwu0615/LeetCode-Record-Sharing-Method/blob/35a948bc3a7d88cfde8cb297bf807ed26ed56543/README.md) | LeetCode activity collection and GIF generation using Pillow. |

The owner removed Ansible-Deploy-To-Edge from the archive. The archive uses one card per canonical repository. [Historical list](https://github.com/Junwu0615/Junwu0615/blob/main/history/v2025.md) · [Current repositories](https://github.com/Junwu0615?tab=repositories)

## Engineering capability tags (2026-12-06, Asia/Taipei)

The owner's Engineering Presentation Enhancement brief supplies the candidate terms. The cards use the same technical terms in both locales and cover professional work and documented independent implementations. The local professional reference is portfolio revision `39081ccbfb995a64c251abc6def56b0d195fe235`. The cited independent documents describe their own project scope. They do not establish employment use, proficiency or service guarantees.

| Capability | Evidence and wording boundary |
| --- | --- |
| Platform Engineering | Platform Genesis [platform overview](https://github.com/Junwu0615/Platform-Genesis/blob/cea8c53427a159f68a71d00b4a4125a5dd8d530e/README.md) supports Kubernetes, K3s, Argo CD, scheduling, cluster operations, GitOps, automation, bootstrap and node lifecycle. [PED-12](https://github.com/Junwu0615/Platform-Genesis/blob/cea8c53427a159f68a71d00b4a4125a5dd8d530e/docs/GitOps-Deployment-Governance-Validation.md) documents Helm values, platform governance and the Argo CD ApplicationSet workflow. |
| Infrastructure Engineering | Platform Genesis's overview and [operating model](https://github.com/Junwu0615/Platform-Genesis/blob/cea8c53427a159f68a71d00b4a4125a5dd8d530e/docs/End-to-End-DevOps-Operating-Model.md) support Terraform, Ansible, declarative infrastructure, environment standardization, configuration management and provisioning. The approved Data Platform Engineer scope supplies Linux and idempotent development standards for automation. |
| DevOps & Delivery | The approved Full Stack Engineer scope covers GitLab CI/CD, Docker, integration and automated delivery. The approved release preparation outcome and AI-Driven SDLC [release workflow and CI evidence](https://github.com/Junwu0615/AI-Driven-SDLC/blob/8df8be4889ca20ae0d8a8789a478ce0b8e201273/README.md) support release management and GitHub Actions within their respective scopes. [Platform Genesis delivery baseline](https://github.com/Junwu0615/Platform-Genesis/blob/cea8c53427a159f68a71d00b4a4125a5dd8d530e/docs/Deployment-Delivery-Baseline.md) covers Git-based source control and GitOps delivery. The portfolio's [build script](../scripts/build-pages.sh) is a Bash implementation. |
| Observability & Reliability | The Platform Genesis overview and [observability validation](https://github.com/Junwu0615/Platform-Genesis/blob/cea8c53427a159f68a71d00b4a4125a5dd8d530e/docs/Observability-Platform-Validation.md) cover Prometheus, Grafana, Loki, Tempo, monitoring, logging, tracing and incident response. PED-08 and PED-12 record scoped fault injection and recovery exercises in the independent platform. |
| Data Platform | The approved professional stages support Apache Airflow, Oracle, Microsoft SQL Server (SQL Server), MinIO, DuckDB, ETL, data pipelines, workflow operation and streaming processing. The archived Airflow-E2E-DevEnv and CAED references above cover Airflow orchestration and PostgreSQL in independent work. |
| Software Engineering | The approved stages cover Python, SQL and reusable automation components. The portfolio build and validation scripts and the archived Database-Template provide examples of reusable automation structure. Automation Frameworks describes that practice within these examples. The AI-Driven SDLC README links C#, ASP.NET Core and xUnit to the ReleaseFlow implementation and documents SDD, DDD, TDD and agentic coding in that independent project. |

The featured project CTA destinations come from the existing content model. AI-Driven SDLC retains its Traditional Chinese website route. The current featured observations use the scenarios documented under [Featured engineering projects](#featured-engineering-projects).
