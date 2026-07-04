# 🚀 Passant's DevOps Journey

Learning DevOps the hands-on way: take **one small app** and, phase by phase,
containerize it → automate it → deploy it to the cloud → run it on Kubernetes →
monitor it. This repo holds both the **learning plan** and the **project itself**.

---

## 📁 What's in this repo

```
passant/
├── README.md                             ← you are here
├── docs/
│   ├── DevOps_Roadmap_6-8_Months.docx     ← what to learn + free resources
│   ├── DevOps_HandsOn_Companion_Plan.md   ← how to learn (build > watch) + weekly rhythm
│   └── DevOps_Capstone_Project_Snip.md    ← the project, broken into tasks per phase
└── snip/                                  ← 👈 THE PROJECT (real, working code)
    ├── app/                               ← the application (already built — just run it)
    └── README.md                          ← how to run the app
```

| Document | Read it when you want to know… |
|----------|-------------------------------|
| `docs/DevOps_Roadmap_6-8_Months.docx` | *What* to learn, in what order, with free resources |
| `docs/DevOps_HandsOn_Companion_Plan.md` | *How* to learn it (build, don't just watch) + weekly rhythm |
| `docs/DevOps_Capstone_Project_Snip.md` | Step-by-step tasks for each phase |
| `snip/` | The living project you build DevOps around for 6–8 months |

> **Key idea:** the app's code is already written for you. Your job is everything
> *around* it — Docker, CI/CD, cloud, Kubernetes, monitoring. That's DevOps.

---

## ✅ Do this today (~30 minutes)

You don't need to know any DevOps yet. Just get the project running once.

```bash
# from the repo root
cd snip

# create an isolated environment
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

# install what the app needs, then start it
pip install -r app/requirements.txt
uvicorn app.main:app --reload
```

Open **http://127.0.0.1:8000/docs**, click `POST /shorten` → **Try it out** →
enter `{"url": "https://kubernetes.io"}` → **Execute**. You just ran a real web
service. 🎉 Day 1 done.

Run the tests (optional): `pytest` → you should see `5 passed`.

---

## 🗺️ The 4 phases

Each phase adds one DevOps layer to the **same** Snip app.
Full task lists: **`docs/DevOps_Capstone_Project_Snip.md`**.

| Phase | Months | You add… | You learn… |
|-------|--------|----------|------------|
| **1 — Foundations** | 1–2 | Bash scripts + Git PR workflow around the app | Linux, Git, scripting |
| **2 — Containers & CI/CD** | 3–4 | Dockerfile + automated pipeline | Docker, GitHub Actions |
| **3 — Cloud & IaC** | 5–6 | Terraform + Ansible on AWS | AWS, Terraform, Ansible |
| **4 — Kubernetes & Monitoring** | 7–8 | K8s manifests + Prometheus/Grafana | Kubernetes, observability |

Tag each phase as a release when you finish it: `v1-foundations`, `v2-cicd`,
`v3-cloud`, `v4-k8s`. It visibly documents your progress.

---

## 💡 Three rules

1. **Build more than you watch.** For every hour of video, two hours in the terminal.
2. **Commit something every week.** A green contribution graph + this one project beats any certificate.
3. **When stuck, search the exact error — don't watch more video.** Debugging *is* the job.
