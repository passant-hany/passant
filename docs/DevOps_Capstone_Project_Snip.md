# Capstone Project: "Snip" — a URL Shortener with Analytics

**The one project you build through your entire DevOps journey.**
Companion to the DevOps Roadmap. Each phase adds a new DevOps layer to the *same* app. By month 8 you have one repo that tells the whole story.

---

## Why this project

A URL shortener (like Bit.ly) is the perfect DevOps teaching project because it touches **every** topic naturally — not artificially:

| It has... | ...which forces you to learn |
|-----------|------------------------------|
| An API + database | Containers, config, secrets |
| Redirects at high volume | Load balancing, scaling, caching |
| **Click counts** | Metrics, dashboards, alerts (Prometheus/Grafana) |
| A stateless web app | Kubernetes deployments & scaling |
| Public URLs | DNS, HTTPS, ingress, security groups |

It's small enough to build in a weekend, but real enough that people immediately understand it in an interview: *"I built a URL shortener and ran it in production on Kubernetes with monitoring."*

**Swappable:** if you'd rather build something else, the exact same task structure works for a **notes/tasks API**, a **image-upload service**, or a **weather-dashboard API**. Snip is just the recommended default. Don't overthink the app — the infrastructure around it is the point.

---

## What Snip does (the whole spec)

A tiny service with four endpoints:

- `POST /shorten` — body `{"url": "https://..."}` → returns `{"code": "ab12cd"}`
- `GET /{code}` — 302 redirect to the original URL, **increments a click counter**
- `GET /stats/{code}` — returns `{"url": "...", "clicks": 42}`
- `GET /health` — returns `200 OK` (Kubernetes needs this later)

**Stack (recommended):**
- **API:** Python + FastAPI (modern, auto-generates docs, beginner-friendly) — or Node/Express if you prefer
- **Database:** PostgreSQL (stores `code → url` + click count)
- **Cache:** Redis (added in Phase 4 for hot lookups — realistic, and gives you a second service to orchestrate)

You do **not** need to be a great programmer. The app is ~150 lines. You can even have me or an AI write the app code — your job is everything *around* it.

---

## How the repo grows (end state)

By the end, one repository looks like this:

```
snip/
├── app/                    # Phase 1 — the application
│   ├── main.py
│   ├── requirements.txt
│   └── tests/
├── Dockerfile              # Phase 2 — containerization
├── docker-compose.yml      # Phase 2 — local multi-service stack
├── .github/workflows/
│   └── ci.yml              # Phase 2 — CI/CD pipeline
├── infra/
│   ├── terraform/          # Phase 3 — AWS infrastructure as code
│   └── ansible/            # Phase 3 — server configuration
├── k8s/                    # Phase 4 — Kubernetes manifests
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── ingress.yaml
│   └── configmap.yaml
├── monitoring/             # Phase 4 — Prometheus + Grafana
│   ├── prometheus.yml
│   └── grafana-dashboard.json
├── scripts/                # Phase 1 — automation scripts
└── README.md               # architecture diagram + how-to-run
```

**This repo is your job application.** Every phase, you commit real work to it.

---

# PHASE 1 — Foundations
### Get Snip running on Linux, versioned in Git
**Definition of Done:** Snip runs on a Linux machine, started by your own script, and lives in a GitHub repo you built with a proper branch → PR → merge workflow.

**Tasks:**
1. [ ] Create the `snip` repo on GitHub. Clone it. Protect `main` (Settings → Branches → require PR).
2. [ ] Write (or generate) the FastAPI app with the four endpoints above, storing data **in memory** for now (a Python dict — no database yet). Keep it simple.
3. [ ] Run it on a Linux environment — WSL, a local VM, or a free cloud box. Test every endpoint with `curl`.
4. [ ] Write **`scripts/run.sh`** — a bash script that: checks Python is installed, installs requirements, starts the app, and logs output to a timestamped file. Add basic error handling (`set -euo pipefail`).
5. [ ] Write **`scripts/backup.sh`** — tars the app directory with a timestamp and prints a summary. (Practice for real ops scripting.)
6. [ ] Do all of this through **feature branches and Pull Requests** — never commit to `main` directly. Aim for ~5 PRs this phase.
7. [ ] Write a first `README.md`: what Snip is, how to run it.

**DevOps skills practiced:** Linux CLI, bash scripting, Git branching, PR workflow, SSH.

**Stretch:** add a couple of `pytest` tests for the `/shorten` endpoint (you'll need them in Phase 2).

---

# PHASE 2 — Containers & CI/CD
### Containerize Snip and automate build/test/deploy
**Definition of Done:** every Pull Request automatically runs tests, builds a Docker image, and pushes it to a registry. `docker compose up` runs the whole app + database on any machine.

**Tasks:**
1. [ ] Swap in-memory storage for **PostgreSQL**. The app now connects to a DB via an environment variable (`DATABASE_URL`) — your first taste of **configuration, not hardcoding**.
2. [ ] Write a **`Dockerfile`** for the app by hand. Understand every line (base image, copy, install, expose, run). No copy-paste.
3. [ ] Write **`docker-compose.yml`** running two services: `api` + `postgres`. One command — `docker compose up` — starts everything.
4. [ ] Write real **`pytest` tests** for all endpoints.
5. [ ] Write **`.github/workflows/ci.yml`** — a GitHub Actions pipeline triggered on every PR that:
   - runs the tests
   - builds the Docker image
   - pushes it to **GitHub Container Registry** (tagged with the commit SHA)
6. [ ] **Break the pipeline on purpose.** Push a failing test → watch it go red → fix it. Then break the Docker build → fix it. *This debugging is the actual skill.*
7. [ ] Add a status badge to your README.

**DevOps skills practiced:** Docker, Docker Compose, environment-based config, CI/CD, automated testing, container registries.

**Stretch:** add a `lint` step and make the pipeline fail on lint errors too.

---

# PHASE 3 — Cloud & Infrastructure as Code
### Deploy Snip to AWS — provisioned entirely in code
**Definition of Done:** you can create and destroy Snip's entire cloud infrastructure with `terraform apply` / `terraform destroy`, and a configured server runs your container. Zero clicks in the AWS console.

**⚠️ Do these FIRST, before creating anything:**
- [ ] Create AWS account, set a **billing alarm at $5**.
- [ ] Rule: `terraform destroy` at the end of *every* session. Nothing runs overnight.

**Tasks:**
1. [ ] Write **Terraform** (`infra/terraform/`) that provisions:
   - a VPC + subnet + security group (open ports 22 and 80 only)
   - one EC2 instance
   - *(stretch: an RDS Postgres instance instead of a container DB)*
2. [ ] Run the full cycle — `terraform plan` → `apply` → `destroy` → `apply` — until it's muscle memory. **This is both a core skill and your cost control.**
3. [ ] Write an **Ansible playbook** (`infra/ansible/`) that configures the EC2 box: installs Docker, logs into the registry, pulls your image, runs the container.
4. [ ] Point a browser at the EC2 public IP → Snip responds. You just deployed to the cloud, reproducibly.
5. [ ] Extend your GitHub Actions pipeline to **deploy** on merge to `main` (SSH in, pull the new image, restart).
6. [ ] Store secrets (DB password, registry token) properly — GitHub Actions secrets + Terraform variables, never in code.

**DevOps skills practiced:** AWS (EC2, VPC, IAM, security groups), Terraform (IaC, state, plan/apply), Ansible (config management), secrets handling, cloud deployment.

**Cert to take right after:** **HashiCorp Terraform Associate (~$70)** — best value, reinforces exactly this.

---

# PHASE 4 — Kubernetes & Monitoring
### Run Snip at scale, with full observability
**Definition of Done:** Snip runs on Kubernetes with multiple replicas, and you can show a live Grafana dashboard of its traffic + one working alert.

**Tasks:**
1. [ ] Add **Redis** as a cache layer: hot `code → url` lookups hit Redis before Postgres. Now you have three services to orchestrate — realistic.
2. [ ] Spin up a local cluster with **kind** or **minikube** (free, no cloud bill).
3. [ ] Write Kubernetes manifests **by hand** (`k8s/`):
   - `deployment.yaml` — Snip with **3 replicas**, plus liveness/readiness probes hitting `/health`
   - `service.yaml` — expose it internally
   - `ingress.yaml` — route external traffic in
   - `configmap.yaml` + a `secret` — inject DB/Redis config
4. [ ] `kubectl apply` the whole thing. Kill a pod (`kubectl delete pod ...`) → watch Kubernetes **self-heal** by recreating it. This moment is why K8s exists.
5. [ ] Add a **`/metrics` endpoint** to the app (Prometheus format): total redirects, redirects per code, request latency.
6. [ ] Deploy **Prometheus** to scrape those metrics, and **Grafana** to visualize.
7. [ ] Build **one Grafana dashboard**: redirects per second, error rate, p95 latency.
8. [ ] Configure **one alert**: fire if the error rate crosses a threshold.
9. [ ] Finalize the **README**: architecture diagram (app → ingress → pods → DB/cache → Prometheus/Grafana), and how to run each layer.

**DevOps skills practiced:** Kubernetes (pods, deployments, services, ingress, configmaps, secrets, probes, self-healing, scaling), Prometheus, Grafana, observability, alerting.

**Cert (optional):** CKA (~$395) — only once you can write those manifests from memory.

---

## The finish line

When you're done you can say, truthfully, in any interview:

> *"I built a URL shortener and took it all the way to production: containerized with Docker, automated build-test-deploy with GitHub Actions, infrastructure provisioned on AWS with Terraform and Ansible, running on Kubernetes with 3 replicas and self-healing, monitored with Prometheus and Grafana dashboards and alerting. Here's the repo."*

Most junior DevOps candidates cannot say any of that. You'll be able to say all of it — backed by real IBM/World Bank infrastructure experience underneath.

## Working rhythm

- **Each phase = one big feature branch** merged into `main` at the end (or several smaller PRs — even better).
- **Commit something every week.** A green contribution graph + this repo beats any certificate.
- **When stuck, don't watch more video — search the specific error.** Debugging *is* the job.
- Tag each phase completion as a Git release: `v1-foundations`, `v2-cicd`, `v3-cloud`, `v4-k8s`. It visibly documents your progress.
