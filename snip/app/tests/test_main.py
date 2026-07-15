"""
Tests for Snip.

These matter for DevOps, not just for developers: in Phase 2 your CI/CD
pipeline runs these automatically on every Pull Request. If a change breaks the
app, the pipeline goes red and blocks the merge. That's the whole point of
automated testing in a pipeline — so you don't ship a broken app.

Run them with:
    pytest
"""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    """The health check should always return ok."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_shorten_returns_a_code():
    """Shortening a valid URL should give back a code."""
    response = client.post("/shorten", json={"url": "https://example.com"})
    assert response.status_code == 200
    body = response.json()
    assert "code" in body
    assert len(body["code"]) == 6
    assert body["url"] == "https://example.com/"


def test_shorten_rejects_bad_url():
    """A value that isn't a URL should be rejected automatically (422)."""
    response = client.post("/shorten", json={"url": "not-a-url"})
    assert response.status_code == 422


def test_redirect_works_and_counts_clicks():
    """Visiting a short code should redirect and increment the click count."""
    # Create a short link.
    code = client.post("/shorten", json={"url": "https://example.com"}).json()["code"]

    # Visit it (don't auto-follow the redirect, so we can inspect it).
    response = client.get(f"/{code}", follow_redirects=False)
    assert response.status_code == 302
    assert response.headers["location"] == "https://example.com/"

    # The click should now be counted.
    stats = client.get(f"/stats/{code}").json()
    assert stats["clicks"] == 1


def test_unknown_code_returns_404():
    """Asking for a code that doesn't exist should be a clean 404."""
    assert client.get("/stats/zzzzzz").status_code == 404
    assert client.get("/zzzzzz", follow_redirects=False).status_code == 404
