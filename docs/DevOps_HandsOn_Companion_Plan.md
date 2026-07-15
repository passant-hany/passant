# DevOps Hands-On Practice Plan

**Companion to:** *DevOps Learning Roadmap — 6–8 Month Accelerated Plan*
**For:** Passant
**Optimized for:** Fastest path to employable
**Principle:** You get hired for what you can *build and debug*, not what you've watched. This plan replaces "hours studied" with "things shipped."

---

## The one rule

**Watch the minimum, build the maximum.** For every hour of video, spend at least two hours with your hands on a terminal. If you're ever unsure what to do next, the answer is: go break something and fix it.

## The spine: one project, all 4 phases

Don't do four disconnected topics. Take **one small app** and evolve it the whole way. This becomes your capstone repo — which *is* your job application.

> **The app:** a tiny REST API (Python/Flask or Node/Express) with one database (Postgres). Keep it trivial — a "notes" or "tasks" API. The app is not the point; the infrastructure around it is.

| Phase | What you do to the app |
|-------|------------------------|
| 1 | Run it on Linux, script its startup, version it in Git with real PR workflow |
| 2 | Containerize it, build a CI/CD pipeline that tests + builds + pushes the image |
| 3 | Provision its cloud infra with Terraform, configure the box with Ansible |
| 4 | Deploy it to Kubernetes, add Prometheus + Grafana monitoring |

By the end you have **one repo** containing the app, Dockerfile, CI/CD workflow, Terraform, and K8s manifests, with a README architecture diagram. That repo is worth more than any certificate.

---

## What to CUT (to go faster)

Employability-optimized means dropping anything that doesn't show up in job listings or your capstone:

- **Jenkins — skip entirely.** Learn it later *only if* a specific job you want names it. GitHub Actions covers the CI/CD skill.
- **Deep Ansible — skip.** Learn just enough to configure one server (install Docker, deploy a container). Terraform is the priority.
- **Python beyond basics — skip.** You need enough to read/modify scripts and understand the sample app. You are not becoming a developer.
- **Certification perfectionism — skip.** One cert early (below). Don't stack four.
- **CompTIA Network+ full course — skip the cert.** Watch enough networking to understand DNS/ports/load balancers/subnets, then move on. You don't need the exam.

---

## Phase 1 — Foundations (Months 1–2)
**Done when you can:** live in a Linux terminal, script a real task, and run a proper Git PR workflow.

**Ship these:**
- [ ] **OverTheWire Bandit** — clear levels 0 → 20+. This teaches more real Linux than any video. Do it first.
- [ ] **Backup script** — a bash script that tars a directory, timestamps it, logs its output to a file, and prints a summary. Add error handling. Put it on GitHub.
- [ ] **Git workflow** — create a repo, work on a `feature/` branch, open a Pull Request, merge it. Never push straight to `main`. Do this ~10 times until it's automatic.
- [ ] **Learn Git Branching** — complete through the rebase levels.
- [ ] The sample API cloned and running on a Linux box (a local VM, WSL, or a free cloud box), started by your own script.

**Watch (minimum):** NetworkChuck Linux basics; enough networking to understand DNS, ports, HTTP/S, load balancers, subnets. Stop there.

---

## Phase 2 — Containers & CI/CD (Months 3–4)
**Done when you can:** containerize an app from a blank file and debug a red pipeline.

**Ship these:**
- [ ] **Dockerfile from scratch** for the sample API — typed by hand, no copy-paste. Understand every line.
- [ ] **docker-compose.yml** running the API + Postgres together with one `docker compose up`.
- [ ] **GitHub Actions pipeline** triggered on every PR that: runs the tests → builds the image → pushes it to a registry (GitHub Container Registry or Docker Hub).
- [ ] **Break it on purpose, fix it.** Push a failing test, watch the pipeline go red, fix it. Then break the build step. Debugging red builds *is* the skill employers pay for.
- [ ] Push a versioned image tag on every merge to `main`.

**Watch (minimum):** TechWorld with Nana Docker course + GitHub Actions docs. That's enough.

---

## Phase 3 — Cloud & IaC (Months 5–6)
**Done when you can:** stand up and tear down real AWS infra with a single command, and never touch the console.

**⚠️ Before you create anything on AWS:**
- [ ] Set a **billing alarm at $5**. Do this first, day one.
- [ ] Rule: run `terraform destroy` at the end of *every* session. Nothing stays running overnight.

**Ship these:**
- [ ] **Terraform** that provisions an EC2 instance + VPC + security group — **zero clicks in the AWS console.**
- [ ] **`terraform destroy` / `apply` cycle** run until it's muscle memory. This is both a skill and your cost control.
- [ ] **Ansible playbook** (lightweight) that configures the EC2 box: installs Docker, pulls your image, runs the container.
- [ ] Your CI/CD pipeline from Phase 2 now deploys to this cloud infra.
- [ ] AWS fundamentals actually used, not just watched: EC2, S3, VPC, IAM, security groups, CloudWatch.

**Cert (do this one):** **HashiCorp Terraform Associate (~$70)** right after this phase. Cheapest, highest signal-per-dollar, reinforces exactly what you just built.

**Watch (minimum):** HashiCorp Learn labs (hands-on, official) + Nana Terraform. Ansible: docs only, just enough for the one playbook.

---

## Phase 4 — Kubernetes & Monitoring (Months 7–8)
**Done when you can:** deploy an app to K8s from memory and show a live dashboard of its health.

**Ship these:**
- [ ] Deploy the app to Kubernetes — start local with **kind or minikube** (free, no cloud bill), then optionally a small managed cluster.
- [ ] **Write the manifests by hand** — Deployment + Service + Ingress — before touching Helm.
- [ ] **Prometheus + Grafana** running against your app.
- [ ] **One Grafana dashboard** showing request rate + error rate, and **one working alert**.
- [ ] Finalize the **capstone repo**: app + Dockerfile + CI/CD + Terraform + K8s manifests + README with an architecture diagram.

**Cert (optional, expensive):** CKA (~$395) — only book it once you can deploy to K8s without notes. Otherwise skip and let the capstone speak.

**Watch (minimum):** TechWorld with Nana K8s course + kubernetes.io interactive tutorial.

---

## Start applying in Month 5 — not Month 8

Fastest-to-employable means job-hunting *runs in parallel*, not after. Once Phase 2 is done (containerized app + CI/CD pipeline on GitHub), you already clear the bar for junior/associate DevOps roles.

- **Month 5:** polish the capstone repo README, write a LinkedIn headline ("IT Support → DevOps | Docker · CI/CD · AWS · Terraform"), start applying to junior DevOps / Cloud / Platform roles.
- **Every phase after:** each new skill goes into the capstone repo *and* onto the CV the same week.
- **Your edge:** years of real IBM/World Bank infra + incident experience. Most junior DevOps candidates have zero production exposure. Lead with that in every interview — it's the hardest part to fake and you already have it.

## Weekly rhythm (8–10 hrs)

- **Weekday evenings (1–2 hrs):** one small build task or lab. Terminal, not video.
- **Weekend block (3–4 hrs):** the phase's main shippable deliverable.
- **End of each week:** commit something to the capstone repo. If nothing was committed, the week didn't count.

## The single most important habit

**Ship one commit to the capstone repo every week for 8 months.** A green GitHub contribution graph plus one real end-to-end project beats any certificate on a junior DevOps application. Consistency is the whole game.
