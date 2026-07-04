"""
Snip — a tiny URL shortener.

This is the Phase 1 version: it keeps all data IN MEMORY (a plain Python
dictionary). That means data disappears when the app restarts — which is fine
for now. In Phase 2 you'll swap the in-memory store for a PostgreSQL database,
and the only part that changes is the `Storage` class near the bottom.

You do NOT need to be able to write this from scratch. Your job is to
understand roughly what each part does, run it, and put DevOps layers around
it (Docker, CI/CD, cloud, Kubernetes, monitoring).

Endpoints:
    POST /shorten        {"url": "https://..."}  ->  {"code": "ab12cd", ...}
    GET  /{code}         redirects (302) to the original URL, counts the click
    GET  /stats/{code}   {"url": "...", "clicks": 42}
    GET  /health         {"status": "ok"}   (Kubernetes uses this later)

Run it locally:
    pip install -r requirements.txt
    uvicorn app.main:app --reload
Then open http://127.0.0.1:8000/docs for an interactive UI.
"""

import secrets
import string

from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl

# ---------------------------------------------------------------------------
# The web application
# ---------------------------------------------------------------------------
app = FastAPI(title="Snip", description="A tiny URL shortener", version="1.0.0")


# ---------------------------------------------------------------------------
# Request/response shapes
#
# Pydantic models describe what data goes in and out. FastAPI uses them to
# validate input automatically — e.g. it rejects a `url` that isn't a real URL,
# so you don't have to write that check yourself.
# ---------------------------------------------------------------------------
class ShortenRequest(BaseModel):
    url: HttpUrl  # must be a valid http/https URL, or FastAPI returns 422


class ShortenResponse(BaseModel):
    code: str
    short_url: str
    url: str


class StatsResponse(BaseModel):
    code: str
    url: str
    clicks: int


# ---------------------------------------------------------------------------
# Short-code generation
#
# A "short code" is the little id at the end of a shortened link, e.g. the
# "ab12cd" in snip.io/ab12cd. We build one from random letters and digits.
# ---------------------------------------------------------------------------
_ALPHABET = string.ascii_letters + string.digits  # a-z A-Z 0-9
_CODE_LENGTH = 6


def generate_code() -> str:
    """Return a random 6-character code like 'aB3xZ9'."""
    return "".join(secrets.choice(_ALPHABET) for _ in range(_CODE_LENGTH))


# ---------------------------------------------------------------------------
# Storage
#
# THIS is the piece you replace in Phase 2. Right now it's a dictionary held in
# memory. Later, each method below becomes a small database query instead.
# The rest of the app never needs to change, because it only talks to this
# class — a clean seam is good DevOps/engineering practice.
# ---------------------------------------------------------------------------
class Storage:
    def __init__(self) -> None:
        # code -> {"url": str, "clicks": int}
        self._links: dict[str, dict] = {}

    def save(self, url: str) -> str:
        """Store a URL under a fresh unique code and return that code."""
        code = generate_code()
        # In the (very unlikely) event the random code is already taken, retry.
        while code in self._links:
            code = generate_code()
        self._links[code] = {"url": url, "clicks": 0}
        return code

    def get(self, code: str) -> dict | None:
        """Return the record for a code, or None if it doesn't exist."""
        return self._links.get(code)

    def add_click(self, code: str) -> None:
        """Increment the click counter for a code."""
        if code in self._links:
            self._links[code]["clicks"] += 1


# A single shared storage instance for the whole app.
store = Storage()


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------
@app.get("/health")
def health():
    """Liveness check. Kubernetes will call this to know the app is alive."""
    return {"status": "ok"}


@app.post("/shorten", response_model=ShortenResponse)
def shorten(request: ShortenRequest):
    """Take a long URL and return a short code for it."""
    url = str(request.url)
    code = store.save(url)
    return ShortenResponse(code=code, short_url=f"/{code}", url=url)


@app.get("/stats/{code}", response_model=StatsResponse)
def stats(code: str):
    """Return how many times a short link has been clicked."""
    record = store.get(code)
    if record is None:
        raise HTTPException(status_code=404, detail="code not found")
    return StatsResponse(code=code, url=record["url"], clicks=record["clicks"])


@app.get("/{code}")
def redirect(code: str):
    """Redirect a short code to its original URL and count the click."""
    record = store.get(code)
    if record is None:
        raise HTTPException(status_code=404, detail="code not found")
    store.add_click(code)
    # 302 = temporary redirect; the browser jumps to the original URL.
    return RedirectResponse(url=record["url"], status_code=302)
