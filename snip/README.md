# Snip — a tiny URL shortener

A DevOps learning capstone. The app itself is deliberately small — the point is
the DevOps layers you build *around* it across four phases (Docker → CI/CD →
Cloud/IaC → Kubernetes + Monitoring).

> **Note for the DevOps learner:** the application code in `app/` is provided
> for you. You don't need to write it. Read it enough to understand what it
> does, run it, and then focus your energy on containerizing, deploying, and
> monitoring it.

## What it does

| Method & path        | What it does                                        |
|----------------------|-----------------------------------------------------|
| `POST /shorten`      | `{"url": "https://..."}` → returns a short `code`   |
| `GET /{code}`        | Redirects to the original URL, counts the click     |
| `GET /stats/{code}`  | Returns the URL and how many times it was clicked   |
| `GET /health`        | Returns `{"status": "ok"}` (used by Kubernetes)     |

Data is stored **in memory** for now (Phase 1). You'll swap in PostgreSQL in
Phase 2 — only the `Storage` class in `app/main.py` changes.

## Run it locally

```bash
# 1. (optional but recommended) create a virtual environment
python3 -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate

# 2. install dependencies
pip install -r app/requirements.txt

# 3. start the app
uvicorn app.main:app --reload
```

Now open **http://127.0.0.1:8000/docs** — an interactive UI where you can try
every endpoint from the browser. No code needed.

### Try it from the terminal

```bash
# shorten a URL
curl -X POST http://127.0.0.1:8000/shorten \
     -H "Content-Type: application/json" \
     -d '{"url": "https://kubernetes.io"}'
# -> {"code":"aB3xZ9","short_url":"/aB3xZ9","url":"https://kubernetes.io/"}

# follow the short link (use your own code)
curl -L http://127.0.0.1:8000/aB3xZ9

# see the click count
curl http://127.0.0.1:8000/stats/aB3xZ9
```

## Run the tests

```bash
pip install -r app/requirements.txt
pytest
```

In Phase 2 these same tests run automatically in your CI/CD pipeline on every
Pull Request.

## Project layout

```
snip/
├── app/
│   ├── main.py            # the whole application (~130 lines, commented)
│   ├── requirements.txt
│   ├── __init__.py
│   └── tests/
│       └── test_main.py
├── .gitignore
└── README.md
```

Phases 2–4 add: `Dockerfile`, `docker-compose.yml`, `.github/workflows/`,
`infra/terraform/`, `infra/ansible/`, `k8s/`, and `monitoring/`.
See the *Capstone Project* guide for the task list per phase.
```
