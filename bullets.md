# Experience & Project Bullet Bank

Master library of ready-to-paste Markdown bullet points for [cv.md](cv.md). Every bullet currently used in `cv.md` is marked `[ACTIVE]`; alternative phrasings (`[VARIANT]`) and extra bullets (`[EXTRA]`) are grouped by role and tagged by focus area so you can swap them in per job posting without rewriting from scratch.

> **Rule of thumb:** Keep **Page 1** to ~14–16 experience bullets total (7 at Hapag-Lloyd, 6 at Intel Engineer, 2 at Intel Intern) and **Page 2** Homelab to ~5–6 bullets so the Typst build stays cleanly on 2 pages.

## Quick Role Presets

| Target Role | Suggested Swaps / Emphasis |
| :--- | :--- |
| **Cloud / AWS / Platform SRE** | Lead Hapag-Lloyd with `HL-1` (or `HL-1b`), `HL-2`, `HL-6`, `HL-7`, `HL-3`; keep `IN-1`, `IN-2`, `IN-7`; on Homelab use `HLAB-1b`, `HLAB-5`, `HLAB-10` (CI/ARC/Zot) |
| **Kubernetes / Systems / Linux SRE** *(e.g. Akamai ACDC / Senior II)* | Keep `HL-1`, `HL-2` (or `HL-11`), `HL-7` (or `HL-10`); lead Intel with `IN-1`, `IN-2`, `IN-4`, `IN-5`, `IN-7`; on Homelab pick `HLAB-1b`, `HLAB-6`, `HLAB-7` (Prometheus cardinality), `HLAB-9` (networking/security) |
| **AI / Inference Cloud SRE** *(e.g. Akamai Inference Cloud)* | Highlight `HL-6` (LLM risk pipeline on ECS Fargate) + `HL-7` (APM incident RCA) + `HLAB-8` (n8n + Alertmanager + ephemeral GPU/Ollama triage) + `HLAB-1b` (multi-arch K8s) + `HLAB-7` (Prometheus observability) |
| **CI/CD & DevSecOps Engineer** | Keep `HL-1`, `HL-3`, `HL-4`, `HL-6`, `HL-7a`; lead Intel with `IN-1`, `IN-2`, `IN-3`, `IN-4`, `IN-7`; on Homelab pick `HLAB-4`, `HLAB-5`, `HLAB-10` |

---

## Professional Experience

### FIS Site Reliability Engineer — Hapag-Lloyd AG
_Gdańsk, Poland · Mar 2025 – Present_

#### Currently in `cv.md` `[ACTIVE]`

- `HL-1` `[ACTIVE]` `[AWS · Terraform · CI/CD]`
  - **AWS GitLab Runner platform:** Built a team-wide runner fleet with Terraform and EC2 Auto Scaling — a persistent manager, one warm worker for immediate job pickup, and up to **8 ephemeral Spot Instance workers** recycled after every job.
- `HL-2` `[ACTIVE]` `[Observability · Datadog APM · SRE]`
  - **Production observability (Datadog):** Built version-controlled JSON dashboards and monitors across **72 WebSphere servers** (52 prod, 20 dev/QA) and **up to ~50k queries/s** DB2 APM telemetry (throughput, latency, concurrency, JDBC pools, JVM).
- `HL-3` `[ACTIVE]` `[DevSecOps · Terraform · CI/CD]`
  - **IaC security scanning:** Integrated Trivy into GitLab CI pipelines to scan Terraform code for security misconfigurations, enforcing automated pre-provision security gates on every MR before apply.
- `HL-4` `[ACTIVE]` `[Deployment · Reliability]`
  - **Faster deployments:** Implemented in-place WAR file replacement to eliminate full application server restarts during deployment, reducing average deployment time from **22 to 6 minutes**.
- `HL-5` `[ACTIVE]` `[Automation · Bash · Legacy Modernization]`
  - **Mainframe & WLP automation:** Automated legacy FIS (Freight Information System) deployments on IBM Mainframe by replacing manual UrbanCode Deploy GUI configuration with version-controlled Bash scripts, and redesigned WLP (WebSphere Liberty Profile) configuration scripts for easier review and maintenance.
- `HL-6` `[ACTIVE]` `[AWS · Python · AI/LLM · Terraform]`
  - **AI-assisted release risk assessment:** Built an automated pipeline analyzing **70–150 MRs** per bi-weekly release — a Python tool parses release MRs and assembles repository context for an LLM-powered analysis workflow (GitHub Copilot) generating classified risk reports (Critical–Low) on a Terraform-provisioned AWS ECS Fargate runner.
- `HL-7` `[ACTIVE]` `[SRE · Incident Investigation · Postmortems · Datadog APM]`
  - **Incident investigation & postmortems:** Investigated production incidents with Database and Core Apps teams; traced an apparent **10× CPU spike** to a Workload Manager (WLM) misclassification in under 2h using Datadog APM and changes across 23 repos, avoiding an unnecessary rollback, and led the postmortem and preventive release checks.

#### Variants & Additional Bullets `[VARIANT / EXTRA]`

- `HL-1b` `[VARIANT]` `[AWS · FinOps · Reliability]` — *Emphasizes shared platform consolidation, Spot cost efficiency & clean build isolation*
  - **Shared AWS CI platform:** Provisioned a Terraform-managed, group-wide GitLab Runner platform on AWS EC2 Auto Scaling (24/7 manager, one warm worker, up to **8 ephemeral Spot Instance workers** replaced after every job), giving teams a shared autoscaling alternative to per-repo ECS runners while guaranteeing clean build isolation.
- `HL-2b` `[VARIANT]` `[Observability · SRE]` — *De-emphasizes WebSphere branding, emphasizes production observability at scale + alert tuning*
  - **Production observability & alert tuning:** Built Datadog dashboards, monitors (version-controlled as JSON in Git), and threshold-based alerts across **72 application servers** (52 prod, 20 dev/QA; online and batch workloads), tuning noisy alerts to cut alert fatigue and accelerate incident diagnosis.
- `HL-2c` `[EXTRA]` `[Observability · Alert Hygiene · Git]` — *Standalone bullet highlighting monitors-as-code & alert noise reduction*
  - **Alert hygiene & monitors-as-code:** Stored Datadog monitor definitions as version-controlled JSON in Git and tuned noisy threshold alerts across production and non-production environments so on-call notifications focus strictly on actionable issues.
- `HL-4b` `[VARIANT]` `[Release Engineering · Reliability]` — *Frames the 22→6 min win around zero-restart release velocity instead of WebSphere*
  - **Release velocity:** Eliminated full application server restarts during releases by implementing in-place artifact replacement, cutting average deployment time by **73% (22 to 6 minutes)**.
- `HL-6c` `[VARIANT]` `[AWS · Python · AI/LLM · Terraform]` — *Quantified version of `HL-6` with real release cadence & MR volume*
  - **AI deployment risk pipeline:** Built an automated release risk assessment pipeline analyzing **70–150 MRs per bi-weekly release** — a Python tool parses release-scope MRs and assembles repository context for a GitHub Copilot agent (LLM) to produce classified risk reports (Critical–Low), running on an event-driven **AWS ECS Fargate** runner provisioned via Terraform.
- `HL-7a` `[VARIANT]` `[CI/CD]` — *Split from `HL-7` if you want separate CI/CD and Incident Response bullets*
  - **Enterprise CI/CD operations:** Operated and maintained Jenkins and GitLab CI/CD pipelines powering build, validation, and release workflows for the global FIS shipping platform.
- `HL-7b` `[VARIANT]` `[SRE · Incident Response · Cross-team]` — *Split from `HL-7` for pure SRE / on-call focused roles*
  - **Production incident response:** Partnered with Database and Core Applications teams to triage, root-cause, and resolve production incidents on mission-critical global logistics systems.
- `HL-8` `[EXTRA]` `[Automation · GitOps/Version Control]` — *Shorter replacement for `HL-5` when targeting cloud-native companies that don't care about IBM Mainframe/UrbanCode*
  - **Deployment-as-code modernization:** Replaced manual GUI-driven release procedures with version-controlled, reviewable Bash automation across legacy enterprise platforms, reducing operator error and simplifying maintenance.
- `HL-9` `[HISTORY]` `[Observability · ELK · Grafana · Datadog]` — *Recovered from `f81bc8d`; backs up `ELK Stack` in Technical Skills*
  - **Multi-stack production troubleshooting:** Diagnosed production reliability and performance issues across WebSphere Liberty and mainframe infrastructure using **Datadog, Grafana, and the ELK stack** for deep log analysis and operational visibility.
- `HL-6a` `[HISTORY]` `[AWS · ECS Fargate · Terraform]` — *Split AWS-focused half of `HL-6` (from `fd07eed`) for Cloud/AWS roles*
  - **Event-driven AWS ECS Fargate runners:** Provisioned an event-driven **AWS ECS Fargate** GitLab runner via Terraform to execute periodic release-scope monitoring and automated deployment risk evaluations.
- `HL-6b` `[HISTORY]` `[Python · AI/LLM · Automation]` — *Split Python/AI-focused half of `HL-6` (from `fd07eed`)*
  - **Automated release risk analysis:** Developed a Python tool that parses release-scope MRs and assembles repository context for an LLM agent to generate classified deployment risk reports (Critical–Low) with diagnostic summaries.
- `HL-10` `[EXTRA]` `[SRE · Incident RCA · Postmortems · Datadog APM]` — *Full standalone incident & postmortem bullet (great for Senior SRE / Reliability roles)*
  - **Production incident RCA & postmortem:** Investigated an apparent **10× DB2 CPU spike** across 4 production LPARs after a bi-weekly release — correlated unsampled Datadog APM telemetry against 23 GitLab release repos to trace a WLM service-class misclassification in **under 2 hours**, preventing an unnecessary rollback, leading the formal 5-Whys postmortem, and adding an automated pre-release check to the release-risk analyzer.
- `HL-11` `[EXTRA]` `[Observability · Datadog APM · Little's Law · DB2]` — *Standalone Datadog APM DB2 dashboard bullet (swap in for Observability / Performance SRE roles)*
  - **Database APM observability:** Designed a JSON-as-code Datadog APM dashboard monitoring **up to ~50k DB2 queries/s** across 4 production LPARs (throughput, p50/p95/p99 latency, error rate, JDBC connection pools, and timeframe-independent Average Active Queries concurrency derived via Little's Law) to speed up post-release regression triage.

---

### Infrastructure and DevOps Engineer — Intel Technology Poland
_Gdańsk, Poland · Jul 2022 – Dec 2024_

#### Currently in `cv.md` `[ACTIVE]`

- `IN-1` `[ACTIVE]` `[CI/CD · Docker · Linux · Scale]`
  - **Self-hosted runner fleet:** Operated a GitHub Actions fleet (**~64 executors** across Linux and Windows hosts) running Dockerized cross-compilation toolchains for Intel Ethernet diagnostics (**~60–75 CI runs/day**, 15 engineers).
- `IN-2` `[ACTIVE]` `[Kubernetes · Workload Isolation · CI/CD]`
  - **CI workload tiering (Kubernetes ARC):** Adopted Intel's platform Kubernetes ARC runners for lightweight workflows (linters, stale-PR cleanup), isolating heavy C cross-compilation and Coverity scans on dedicated Docker hosts to prevent resource contention.
- `IN-3` `[ACTIVE]` `[DevSecOps · Static Analysis · QA]`
  - **Static analysis gates:** Established the first Coverity static analysis gates in CI pipelines, identifying **300+ critical bugs** and enabling direct triage within PR workflows.
- `IN-4` `[ACTIVE]` `[Build Systems · Parallelism · Multi-platform · Linux]`
  - **Multi-platform SDK orchestration:** Parallelized build orchestration and CI pipelines for a core internal SDK and 7 dependent tools, spanning cross-compilation across six target platforms (Linux, Windows, ESXi, EFI, FreeBSD, Solaris) and multiple architectures with consistent SDK versioning.
- `IN-5` `[ACTIVE]` `[Build Systems · Toolchains · Firmware · C]`
  - **Toolchain modernization:** Migrated legacy EFI (**UDK2010 → EDK2**) and ESXi (**6.3 → 9.0**) builds, updating build scripts, toolchains, dependencies, and C code so libraries and tools compiled cleanly and passed test suites.
- `IN-6` `[ACTIVE]` `[Documentation · Enablement]`
  - **Developer enablement:** Conducted technical training, authored CI/CD and static analysis documentation, and built triage guides to help teams integrate Coverity into their development workflow.
- `IN-7` `[ACTIVE]` `[Reliability · SRE · CI/CD]`
  - **Pipeline reliability:** Implemented CI job timeouts and health checks, preventing runner starvation caused by third-party tool hangs.

#### Variants & Additional Bullets `[VARIANT / EXTRA]`

- `IN-1b` `[VARIANT]` `[Linux · Systems · Docker · Scale]` — *Sharper systems/Docker/throughput framing with real daily run volume (~60–75 runs/day)*
  - **Containerized build infrastructure:** Operated high-core self-hosted GitHub Actions runners (**~64 executors** across Linux and Windows) running **Dockerized cross-compilation toolchains** for Intel Ethernet diagnostic C libraries and tools, handling **~60–75 CI runs/day** across a 15-engineer team.
- `IN-2b` `[VARIANT]` `[Kubernetes · Workload Isolation · CI/CD]` — *100% interview-accurate framing of adopting platform ARC runners for workload tiering*
  - **CI workload tiering (Kubernetes ARC):** Adopted Intel's platform Kubernetes ARC runners for lightweight workflows (linters, stale-PR cleanup), isolating heavy C cross-compilation and Coverity static analysis on dedicated bare-metal Docker hosts to prevent resource contention across **15 engineers**.
- `IN-7b` `[VARIANT]` `[SRE · Reliability]` — *Emphasizes runner availability & fault tolerance*
  - **Fault-tolerant CI execution:** Eliminated fleet-wide runner starvation from wedged third-party toolchains by introducing automated job timeouts, health checks, and failure isolation across build pipelines.
- `IN-11` `[HISTORY]` `[Docker · Containers · CI/CD]` — *Recovered from `e1a5974`–`f81bc8d`*
  - **Containerized CI build environments:** Implemented **Docker** containerization across multiple CI pipelines to standardize cross-compilation toolchains and build environments, eliminating host-drift issues and improving build reproducibility.
- `IN-8` `[HISTORY]` `[Bash · Automation · Runner Provisioning]` — *Recovered from `f81bc8d`; emphasizes scripting & fleet automation*
  - **Automated runner provisioning:** Automated provisioning and environment scaling across hybrid Linux/Windows self-hosted GitHub Actions runners using shell scripts.
- `IN-9` `[EXTRA]` `[Linux · Systems · Firmware · Cross-compilation]` — *High-signal systems/low-level engineering bullet (great for Akamai / systems SRE roles)*
  - **Legacy toolchain modernization & ARM support:** Migrated legacy EFI build infrastructure and C codebases from **UDK2010 to modern EDK2**, upgraded **ESXi cross-compilation toolchains from 6.3 to 9.0** for Intel Ethernet diagnostic tools, and implemented **ARM cross-compilation** support for the core SDK and dependent tools.
- `IN-10` `[EXTRA]` `[CI/CD · Performance · Parallelism]` — *Highlights CI build speed optimization via parallel matrix execution*
  - **Parallel multi-OS build execution:** Parallelized multi-platform CI build pipelines across executors so Linux, Windows, ESXi, EFI, FreeBSD, and Solaris targets compile concurrently, cutting end-to-end PR feedback time.

---

### Software Development Intern — Intel Technology Poland
_Gdańsk, Poland · Mar 2020 – Jun 2022_

#### Currently in `cv.md` `[ACTIVE]`

- `INT-1` `[ACTIVE]` `[Bash · Automation · Git]`
  - **Repository migration:** Automated the migration of **30+ legacy repositories** from TeamForge to GitHub using a custom Bash toolkit, preserving data integrity and easing developers' transition to the new workflow.
- `INT-2` `[ACTIVE]` `[Jenkins · CI/CD · Enablement]`
  - **Jenkins onboarding:** Designed and maintained Jenkins CI pipelines across 8 repositories for a core SDK and its dependent tools, and helped other teams onboard Jenkins into their own CI workflows.

#### Variants `[VARIANT]`

- `INT-1b` `[VARIANT]` `[Bash · Git]` — *Tighter 1-line version if Page 1 ever needs vertical space*
  - **SCM migration toolkit:** Built a Bash automation toolkit to migrate **30+ repositories** from TeamForge to GitHub with full history and data integrity.
- `INT-3` `[HISTORY]` `[Enablement · Git/GitHub · Training]` — *Recovered from `4e6f1d0`–`f81bc8d`*
  - **Git/GitHub team onboarding:** Conducted introductory Git and GitHub training sessions for multiple engineering teams to accelerate version-control adoption and standardize PR workflows.
- `INT-4` `[HISTORY]` `[SWE · Code Review · SDK]` — *Recovered from `4e6f1d0`–`f81bc8d`; useful for SWE-leaning SRE roles*
  - **Internal tooling & SDK integration:** Contributed to internal developer tooling, performed regular code reviews, and built a sample integration application using an internal SDK to demonstrate usage and best practices.

---

## Personal Projects

### GitOps-driven Homelab — [github.com/marcinjurczak/homelab](https://github.com/marcinjurczak/homelab)
_2024 – Present_

#### Currently in `cv.md` `[ACTIVE]`

- `HLAB-1` `[ACTIVE]` `[Kubernetes · GitOps · Storage · Databases]`
  - Architected a multi-arch bare-metal k3s cluster (**7 nodes, 180+ pods**) managed via FluxCD GitOps, running **8 CloudNativePG PostgreSQL clusters** on **Longhorn** replicated NVMe storage.
- `HLAB-2` `[ACTIVE]` `[CI/CD · DevSecOps · Kind · ARC]`
  - Built a GitHub Actions CI/CD pipeline (**Trivy, gitleaks, kube-linter, Renovate**) on self-hosted **ARC runners**, with an ephemeral **kind** cluster for end-to-end Flux reconciliation smoke tests.
- `HLAB-3` `[ACTIVE]` `[Observability · Prometheus · Loki · SRE]`
  - Operated a full observability stack for cluster metrics, logs, and alerting (**Prometheus, Grafana, Loki, Alloy, Alertmanager**) plus **Gatus** for synthetic endpoint monitoring.
- `HLAB-4` `[ACTIVE]` `[Security · Networking · SSO · Secrets]`
  - Hardened cluster security and networking with **SOPS + Age**, **Pod Security Admission** (restricted), NetworkPolicy isolation, **Authentik** SSO, and **Tailscale** Split DNS.
- `HLAB-5` `[ACTIVE]` `[Performance · k6]`
  - Automated infrastructure load and stress testing with **k6** and the k6-operator to identify bottlenecks.
- `HLAB-6` `[ACTIVE]` `[Linux · Ansible · Networking]`
  - Tuned Linux kernel parameters (**sysctl**) across all nodes via Ansible to resolve network and filesystem bottlenecks.

#### Additional Bullets (Mined from Obsidian Homelab Docs) `[VARIANT / EXTRA]`

- `HLAB-1b` `[VARIANT]` `[Kubernetes · Distributed Storage · Databases]` — *Richer replacement for `HLAB-1` showing real HA/stateful depth*
  - Architected a multi-architecture bare-metal k3s Kubernetes cluster (**7 nodes: 3× amd64 HA control-plane/etcd + 4× arm64 workers, 180+ pods**) managed across **11 layered FluxCD Kustomizations** and **34 HelmReleases**, running **8 CloudNativePG PostgreSQL clusters** and **Longhorn** replicated NVMe block storage.
- `HLAB-7` `[EXTRA]` `[Observability · Prometheus · Performance · SRE]` — *Strong SRE signal for observability & metrics-cost roles*
  - Tuned Prometheus cardinality and Alertmanager routing across **38 active scrape jobs** and **30+ GitOps-provisioned Grafana dashboards**, eliminating **5× k3s control-plane scrape duplication (~400k+ duplicate series)** to cut TSDB memory/disk overhead and fix skewed API p99 latency histograms.
- `HLAB-8` `[EXTRA]` `[AI/LLM · GPU · Incident Triage · Automation]` — *Standout bullet for AI / Inference Cloud SRE roles*
  - Built an event-driven alert triage pipeline (**Alertmanager → n8n → ephemeral GPU/Ollama**) that queries live Prometheus/Loki telemetry and GitHub runbooks, enforces cooldown/budget guards with a stale-runtime reaper, and publishes structured incident triage reports.
- `HLAB-9` `[EXTRA]` `[Networking · TLS · Reverse Proxy · DNS]` — *Strong fit for networking / TLS / security-heavy SRE roles (e.g. Akamai)*
  - Automated **TLS certificate lifecycle** with **cert-manager** (Let's Encrypt DNS-01 wildcard certs), deployed **Traefik** via Helm as reverse proxy/ingress behind **MetalLB**, and operated **Blocky** for private LAN DNS resolution alongside **Authentik** SSO/ForwardAuth, **Tailscale** VPN mesh, Pod Security Admission (`restricted`), and `NetworkPolicy` segmentation.
- `HLAB-10` `[EXTRA]` `[DevSecOps · CI/CD · Supply Chain]` — *Great for Platform / DevSecOps roles*
  - Built an automated GitOps PR quality gate in GitHub Actions (`kubeconform`, `kube-linter`, `gitleaks`, SOPS encryption validation, Trivy IaC `CRITICAL` blocking, Renovate) executed on self-hosted `amd64`/`arm64` ARC runners backed by an internal **Zot** OCI pull-through registry mirror.
- `HLAB-11` `[EXTRA]` `[Synthetic Monitoring · Reliability]` — *Alternative/companion to `HLAB-3`*
  - Deployed **Gatus** synthetic monitoring (**40+ endpoints**) alongside Prometheus, Alertmanager, Loki, and Alloy with dual-channel Discord/Gotify alerting and GitOps webhook reconciliation via Cloudflare Tunnel.

---

### Infrastructure as Code — Ansible & Git
_2021 – Present_

- `ANS-1` `[ACTIVE]` `[Ansible · Linux]`
  - Built a configuration management system in Ansible to deploy dotfiles across multiple Linux environments.
- `ANS-2` `[ACTIVE]` `[Ansible · IaC]`
  - Wrote modular, idempotent Ansible roles enabling repeatable OS re-provisioning.
- `ANS-1b` `[VARIANT]` `[Ansible · Linux]` — *Combined single-bullet version if you need space on Page 2*
  - Built a modular, idempotent Ansible configuration management suite to provision and synchronize Linux workstation environments and dotfiles repeatably across Debian, Ubuntu, and Arch hosts.

---

### Open Source Contribution — Seerr Helm Chart
_GitHub · 2026_

- `OSS-1` `[ACTIVE]` `[Helm · Kubernetes · Networking]`
  - Contributed [PR #2979](https://github.com/seerr-team/seerr/pull/2979) to the official Seerr Helm chart, implementing custom service annotations via Go template functions to enable advanced networking configurations such as Tailscale routing.

---

## Tailorable Summary Snippets

Swap the first 1–2 sentences of `## Summary` in [cv.md](cv.md) depending on the target role:

- **`SUM-DEFAULT` `[ACTIVE]` (General SRE / DevOps):**
  > Site Reliability / DevOps Engineer with 6+ years of experience designing scalable CI/CD platforms, automating infrastructure as code, and keeping production systems observable and reliable. Hands-on with AWS, Terraform, Ansible, Kubernetes, Linux, and observability stacks (Datadog, Prometheus, Grafana, Loki) across enterprise environments and a GitOps-managed bare-metal cluster. Partner closely with developer and database teams to modernize legacy workflows, investigate production incidents, and remove deployment friction — and enjoy documenting and teaching what I build.

- **`SUM-CLOUD` `[VARIANT]` (Cloud / AWS / Platform SRE):**
  > Site Reliability & Platform Engineer with 6+ years of experience designing AWS infrastructure with Terraform, building autoscaling CI/CD platforms (EC2 Spot, ECS Fargate, Kubernetes ARC), and operating observability pipelines across production fleets (Datadog, Prometheus, Grafana, Loki). Focused on reliability, release automation, and shift-left security guardrails, partnering closely with engineering teams to eliminate deployment bottlenecks and resolve production incidents.

- **`SUM-K8S-LINUX` `[VARIANT]` (Linux / Kubernetes / Infrastructure SRE — e.g., Akamai):**
  > Site Reliability Engineer with 6+ years of experience operating Linux-heavy infrastructure, multi-platform build systems, and Kubernetes platforms (ARC, bare-metal HA k3s with FluxCD GitOps). Experienced with Terraform, Ansible, Python/Bash automation, kernel/network performance tuning, and full-stack observability (Prometheus, Grafana, Loki, Datadog), collaborating across teams to improve reliability and resolve complex production incidents.

- **`SUM-AI-SRE` `[VARIANT]` (Inference Cloud / AI Platform SRE):**
  > Site Reliability Engineer with 6+ years of experience operating distributed CI/CD, Linux, and Kubernetes infrastructure alongside observability stacks (Prometheus, Grafana, Datadog, Loki) and Terraform/Ansible automation. Hands-on building event-driven LLM/GPU operational workflows (AWS ECS Fargate release risk analysis and Alertmanager-driven ephemeral GPU incident triage) with strict reliability, isolation, and cost guardrails.

---

## Previously Listed Skills Keywords (from Git History)

Handy to swap back into `## Technical Skills` when a posting specifically asks for them (all appeared in earlier commits of `skills.tex`):

- **Infrastructure / Containers:** `Podman`, `Longhorn`
- **CI/CD & Scripting:** `Groovy` (Jenkinsfiles), `CMake`, `GDB`, `UrbanCode Deploy`
- **Security / QA:** `Snyk`, `SonarQube`
- **Backend / Web (older):** `Flask`, `Django`, `REST API`
