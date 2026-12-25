# Marcin Jurczak

**Site Reliability Engineer** · Gdańsk, Poland

[github.com/marcinjurczak](https://github.com/marcinjurczak) · [linkedin.com/in/marcin-jurczak](https://linkedin.com/in/marcin-jurczak) · [jurczak.live](https://jurczak.live)

---

## Summary

Site Reliability / DevOps Engineer with 6+ years of experience designing scalable CI/CD platforms, automating infrastructure as code, and keeping production systems observable and reliable. Hands-on with AWS, Terraform, Ansible, Kubernetes, Linux, and observability stacks (Datadog, Prometheus, Grafana, Loki) across enterprise environments and a GitOps-managed bare-metal cluster. Partner closely with developer and database teams to modernize legacy workflows, investigate production incidents, and remove deployment friction, while documenting and teaching what I build.

## Professional Experience

### Site Reliability Engineer — Hapag-Lloyd Knowledge Center

_Gdańsk, Poland · Mar 2025 – Present_

- **AWS GitLab Runner platform:** Built a team-wide runner fleet with Terraform and EC2 Auto Scaling — a persistent manager, one warm worker for immediate job pickup, and up to **8 ephemeral Spot Instance workers** recycled after every job.
- **Production observability (Datadog):** Built version-controlled JSON dashboards and monitors across **72 WebSphere servers** (52 prod, 20 dev/QA) and **up to ~50k queries/s** DB2 APM telemetry (throughput, latency, concurrency, JDBC pools, JVM).
- **Incident investigation & postmortems:** Investigated production incidents with Database and Core Apps teams; traced an apparent **10× CPU spike** to a Workload Manager (WLM) misclassification in under 2h by correlating Datadog APM with recent changes across 23 repos, avoiding an unnecessary rollback, and led the postmortem and preventive release checks.
- **AI-assisted release risk assessment:** Built an automated pipeline analyzing **70–150 MRs** per bi-weekly release — a Python tool parses release MRs and assembles repository context for an LLM-powered analysis workflow (GitHub Copilot) generating classified risk reports (Critical–Low) on a Terraform-provisioned AWS ECS Fargate runner.
- **Faster deployments:** Implemented in-place WAR file replacement to eliminate full application server restarts during deployment, reducing average deployment time from **22 to 6 minutes**.
- **IaC security scanning:** Integrated Trivy into GitLab CI pipelines to scan Terraform code for security misconfigurations, enforcing automated security gates on every MR before apply.
- **Mainframe & WLP automation:** Automated legacy FIS (Freight Information System) deployments on IBM Mainframe by replacing manual UrbanCode Deploy GUI configuration with version-controlled Bash scripts, and redesigned WLP (WebSphere Liberty Profile) configuration scripts for easier review and maintenance.

### Infrastructure and DevOps Engineer — Intel Technology Poland

_Gdańsk, Poland · Jul 2022 – Dec 2024_

- **Self-hosted runner fleet:** Operated a GitHub Actions fleet (**~64 executors** across Linux and Windows hosts) running Dockerized cross-compilation toolchains for Intel Ethernet diagnostics (**~60–75 CI runs/day**, 15 engineers).
- **CI workload tiering (Kubernetes ARC):** Adopted Intel's platform Kubernetes ARC runners for lightweight workflows (linters, stale-PR cleanup), isolating heavy C cross-compilation and Coverity scans on dedicated Docker hosts to prevent resource contention.
- **Static analysis gates:** Established the first Coverity static analysis gates in CI pipelines, identifying **300+ critical bugs** and enabling direct triage within PR workflows.
- **Multi-platform SDK orchestration:** Parallelized build orchestration and CI pipelines for a core internal SDK and 7 dependent tools, spanning cross-compilation across six target platforms (Linux, Windows, ESXi, EFI, FreeBSD, Solaris) and multiple architectures with consistent SDK versioning.
- **Toolchain modernization:** Migrated legacy EFI (**UDK2010 → EDK2**) and ESXi (**6.3 → 9.0**) builds, updating build scripts, toolchains, dependencies, and C code so libraries and tools compiled cleanly and passed test suites.
- **Developer enablement:** Conducted technical training, authored CI/CD and static analysis documentation, and built triage guides to help teams integrate Coverity into their development workflow.
- **Pipeline reliability:** Implemented CI job timeouts and health checks, preventing runner starvation caused by third-party tool hangs.

### Software Development Intern — Intel Technology Poland

_Gdańsk, Poland · Mar 2020 – Jun 2022_

- **Repository migration:** Automated the migration of **30+ legacy repositories** from TeamForge to GitHub using a custom Bash toolkit, preserving data integrity and easing developers' transition to the new workflow.
- **Jenkins onboarding:** Designed and maintained Jenkins CI pipelines across 8 repositories for a core SDK and its dependent tools, and helped other teams onboard Jenkins into their own CI workflows.

## Skills

| Category                       | Technologies & Tools                                                                       |
| :----------------------------- | :----------------------------------------------------------------------------------------- |
| **Cloud & IaC**                | AWS (VPC, IAM, S3, CloudFront, WAFv2, EC2, ECS Fargate, Auto Scaling), Terraform, Ansible  |
| **Containers & Orchestration** | Kubernetes, Helm, Docker                                                                   |
| **CI/CD**                      | Git, GitHub Actions, GitLab CI/CD, GitLab Runner, Jenkins, GitOps (FluxCD)                 |
| **Observability**              | Datadog (APM), Prometheus, Grafana, Loki, Alloy, Alertmanager                              |
| **Security & Testing**         | Trivy, Coverity, SOPS (Secrets Management), Load Testing (k6)                              |
| **Networking**                 | Traefik, MetalLB, Tailscale, DNS, HTTPS/TLS, Reverse Proxies, Load Balancing               |
| **Programming**                | Python, Bash, C, C++, Make                                                                 |
| **Linux & Systems**            | Linux (Debian, Ubuntu, RHEL, Arch), Troubleshooting, Performance Tuning, Cross-compilation |
| **Languages**                  | Polish (Native), English (C1)                                                              |

## Certifications

### AWS Certified Solutions Architect – Associate (SAA-C03) — Amazon Web Services · [Credly](https://www.credly.com/badges/2c85200c-bd9f-405f-98a4-2fa6fd13abca/public_url)

_Dec 2026_

## Personal Projects

### GitOps-driven Homelab — [github.com/marcinjurczak/homelab](https://github.com/marcinjurczak/homelab)

_2024 – Present_

- Architected a multi-architecture bare-metal k3s cluster (**7 nodes, 180+ pods**) managed via FluxCD GitOps, running **8 CloudNativePG PostgreSQL clusters** on **Longhorn** replicated NVMe storage.
- Designed a Terraform-managed **AWS S3 disaster recovery** stack (**S3 Object Lock**, isolated prefix-locked IAM, **CloudNativePG** Barman Cloud WAL PITR, tiered **Longhorn** backups, rolling Ansible `etcd` S3 snapshots, and append-only **Glacier Deep Archive**).
- Built a GitHub Actions CI/CD pipeline (**Trivy, gitleaks, kube-linter, Renovate**) on self-hosted **ARC runners**, with an ephemeral **kind** cluster for end-to-end Flux reconciliation smoke tests.
- Operated a full observability stack (**Prometheus, Grafana, Loki, Alloy, Alertmanager, Gatus**) and hardened cluster security with **SOPS + Age**, restricted **PSA**, NetworkPolicy isolation, **Authentik** SSO, and **Tailscale** Split DNS.
- Automated load testing (**k6-operator**) and node kernel/network tuning (**sysctl** via Ansible) to resolve storage and network bottlenecks.

### Zero-Cost AWS Portfolio — [jurczak.live](https://jurczak.live) · [github.com/marcinjurczak/jurczak.live](https://github.com/marcinjurczak/jurczak.live)

_2026 – Present_

- Provisioned a **$0/month** static hosting stack in Terraform: private **S3** origin with **CloudFront OAC**, **AWS WAFv2**, free CloudFront Function clean URLs, strict CSP, native S3 state locking, keyless **GitHub Actions OIDC** deploys, and **Trivy** IaC / drift-check CI.

### Infrastructure as Code — Ansible & Git

_2021 – Present_

- Built modular, idempotent **Ansible** roles to automate dotfiles and repeatable Linux workstation re-provisioning.

### Open Source Contribution — Seerr Helm Chart

_GitHub · 2026_

- Contributed [PR #2979](https://github.com/seerr-team/seerr/pull/2979) to the official Seerr Helm chart, adding configurable Service annotations (e.g. to expose the service through the Tailscale Kubernetes operator).

## Education

### M.Sc. in Computer Science — Gdańsk University of Technology (GUT)

_Mar 2021 – Jun 2022_

- Thesis: Programming the front end applications with Elm language

### B.Sc. in Computer Science — Gdańsk University of Technology (GUT)

_Oct 2017 – Feb 2021_

- Thesis: Distributed Online Judging System

## Honors & Awards

### 1st place, Zombathon — for building ToyShare application

_2019_

- Hackathon organized by Aspire Systems and GUT's .NET Group

---

_I consent to the processing of my personal data for the purposes of the recruitment process in accordance with Regulation (EU) 2016/679 (GDPR)._
