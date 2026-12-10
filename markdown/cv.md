# Marcin Jurczak

**Site Reliability Engineer** · Gdańsk, Poland

[REDACTED_PHONE](tel:REDACTED_PHONE) · [redacted@example.com](mailto:redacted@example.com) · [github.com/marcinjurczak](https://github.com/marcinjurczak) · [linkedin.com/in/marcin-jurczak](https://linkedin.com/in/marcin-jurczak)

---

## Summary

Site Reliability / DevOps Engineer with 5 years of experience building and operating CI/CD platforms, automating infrastructure as code (Terraform, Ansible, Helm), and keeping critical systems observable and reliable (Prometheus, Grafana, Datadog). Hands-on with Jenkins, GitLab CI and GitHub Actions, and with Kubernetes and AWS across production CI infrastructure and a GitOps-managed bare-metal cluster. Work closely with developer and database teams to remove deployment friction and resolve production incidents, and enjoy documenting and teaching what I build.

## Professional Experience

### FIS Site Reliability Engineer — Hapag-Lloyd AG

_Gdańsk, Poland · Mar 2025 – Present_

- **AWS GitLab Runner platform:** Built a cost-efficient, team-wide runner fleet with Terraform and EC2 Auto Scaling — a 24/7 manager, one warm worker for immediate job pickup, and up to **8 ephemeral Spot Instance workers** replaced after every job.
- **WebSphere observability:** Built Datadog dashboards and version-controlled JSON monitors across **72 WebSphere Application Servers** (52 prod, 20 dev/QA; online and batch) covering JVM, thread pools, connections, CPU, and memory, tuning noisy alerts to cut alert fatigue and speed up incident response.
- **IaC security scanning:** Integrated Trivy into GitLab CI pipelines to scan Terraform code for security misconfigurations and vulnerabilities, enforcing automated pre-provision security gates on every MR before apply.
- **Faster deployments:** Implemented in-place WAR file replacement to eliminate full application server restarts during deployment, reducing average deployment time from **22 to 6 minutes**.
- **Mainframe & WLP automation:** Automated legacy FIS (Freight Information System) deployments on IBM Mainframe by replacing manual UrbanCode Deploy GUI configuration with version-controlled Bash scripts, and redesigned WLP (WebSphere Liberty Profile) configuration scripts for easier review and maintenance.
- **AI deployment risk pipeline:** Built an automated risk assessment pipeline analyzing **70–150 MRs** per bi-weekly release — a Python tool parses release MRs and assembles repository context, which a GitHub Copilot agent (LLM) analyzes into classified risk reports (Critical–Low) on a Terraform-provisioned AWS ECS Fargate runner.
- **CI/CD & incident response:** Maintained Jenkins and GitLab CI/CD pipelines supporting the FIS platform's build and deployment workflows, and collaborated with Database and Core Applications teams to diagnose and resolve production incidents affecting critical global shipping systems.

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

## Technical Skills

| Category                   | Technologies & Tools                                                                       |
| :------------------------- | :----------------------------------------------------------------------------------------- |
| **Cloud & Infrastructure** | AWS (EC2, ECS Fargate, Auto Scaling), Kubernetes, Helm, Docker, Ansible, Terraform         |
| **CI/CD & DevOps**         | Git, GitHub Actions, Jenkins, GitLab CI/CD, GitLab Runner, GitOps (FluxCD)                 |
| **Observability**          | Datadog, Grafana, Prometheus, Loki, ELK Stack (Elasticsearch, Logstash, Kibana)            |
| **Security & QA**          | Trivy, Coverity, SOPS (Secrets Management), Load Testing (k6)                              |
| **Networking**             | Traefik, MetalLB, Tailscale, DNS, HTTPS/TLS, Reverse Proxies, Load Balancing               |
| **Programming Languages**  | Python, Bash, C, C++, Make                                                                 |
| **Linux & Systems**        | Linux (Debian, Ubuntu, RHEL, Arch), Troubleshooting, Performance Tuning, Cross-compilation |

## Personal Projects

### GitOps-driven Homelab

_2024 – Present_

- Architected a bare-metal Kubernetes cluster (**7 nodes, 180+ pods**) managed entirely via FluxCD GitOps.
- Implemented an automated performance testing framework using **k6** and the k6-operator to conduct load and stress tests on infrastructure services and identify system bottlenecks.
- Deployed a full observability stack (**Prometheus, Grafana, Loki, Alloy**) covering system, hardware, and resource metrics and application logs across the cluster.
- Secured all cluster secrets with **SOPS** encryption in a GitHub GitOps repository so the full cluster configuration stays version-controlled without exposing credentials.
- Built an ephemeral end-to-end test environment in GitHub Actions that bootstraps the cluster's GitOps infrastructure in a throwaway **kind cluster** with per-run SOPS keys, verifies layered Flux reconciliation, and runs in-cluster smoke tests.
- Tuned Linux kernel network parameters (**sysctl**) across all nodes via Ansible to resolve filesystem and network bottlenecks.

### Infrastructure as Code — Ansible & Git

_2021 – Present_

- Built a configuration management system in Ansible to deploy dotfiles across multiple Linux environments.
- Wrote modular, idempotent Ansible roles enabling repeatable OS re-provisioning.

### Open Source Contribution — Seerr Helm Chart

_GitHub · 2026_

- Contributed to the official Seerr Helm chart, implementing custom service annotations via Go template functions to enable advanced networking configurations such as Tailscale routing.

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

- Hackathon organized by Aspire Systems and the GUT's .NET Group

---

_I agree to the processing of personal data provided in this document for realising the recruitment process pursuant to the Personal Data Protection Act of 10 May 2018 (Journal of Laws 2018, item 1000) and in agreement with Regulation (EU) 2016/679 of the European Parliament and of the Council of 27 April 2016 on the protection of natural persons with regard to the processing of personal data and on the free movement of such data, and repealing Directive 95/46/EC (General Data Protection Regulation)._
