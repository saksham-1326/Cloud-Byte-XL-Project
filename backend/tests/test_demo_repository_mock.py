"""Mocked hosted read-only repository routing; no external calls or DB writes."""
from flask import Flask, jsonify, request
import pytest

from backend.hosting import register_public_demo, validate_environment


DEMO = "saksham-1326/cloud-byte-xl-project"
EXERCISES = "ishitanainwal/devops-exercises"


def create_mock_app():
    app = Flask(__name__)
    register_public_demo(app, lambda: None, {DEMO, EXERCISES})

    @app.post("/api/github/repository")
    @app.post("/api/github/file")
    def analyze():
        url=request.json["url"]
        return jsonify(
            status="SUCCESS",
            repository={
                "fullName":url.removeprefix("https://github.com/"),
                "url":url,
            },
            analysis={"overall":75,"issues":[]},
            files=[],
            databaseWarning="Public demo analysis is read-only; this repository was not saved to PostgreSQL.",
        )

    @app.post("/api/ai/v1/train")
    def training():
        raise AssertionError("Public visitor must never initiate training")

    return app


def test_exact_public_demo_repository_authorized_without_write():
    client=create_mock_app().test_client()
    for url in [
        "https://github.com/saksham-1326/Cloud-Byte-XL-Project",
        "https://github.com/SAKSHAM-1326/CLOUD-BYTE-XL-PROJECT",
        "https://github.com/IshitaNainwal/devops-exercises",
        "https://github.com/ISHITANAINWAL/devops-exercises.GIT",
        "www.github.com/IshitaNainwal/devops-exercises.git/",
    ]:
        response=client.post("/api/github/repository",json={"url":url})
        assert response.status_code==200
        assert response.json["status"]=="SUCCESS"
        assert "read-only" in response.json["databaseWarning"]
        assert response.json["repository"]["url"] == url
        assert client.post("/api/github/file",json={"url":url}).status_code==200


def test_other_repositories_refused_and_malformed_urls_refused():
    client=create_mock_app().test_client()
    for url in ["https://github.com/other/repo","https://github.com/other/Cloud-Byte-XL-Project"]:
        resp=client.post("/api/github/repository",json={"url":url})
        assert resp.status_code==403
        assert resp.json["message"]=="Repository is not allowlisted."
        assert client.post("/api/github/file",json={"url":url}).status_code==403
    for url in ["http://github.com/saksham-1326/Cloud-Byte-XL-Project",
                "https://github.com/saksham-1326/Cloud-Byte-XL-Project?secret=x",
                "https://example.com/saksham-1326/Cloud-Byte-XL-Project",
                "https://github.com:443/IshitaNainwal/devops-exercises",
                "https://user@github.com/IshitaNainwal/devops-exercises",
                "https://github.com/IshitaNainwal/devops-exercises#",
                "https://github.com/IshitaNainwal/devops-exercises?",
                "https://github.com/IshitaNainwal//devops-exercises",
                "https://github.com/ignored/../IshitaNainwal/devops-exercises"]:
        assert client.post("/api/github/repository",json={"url":url}).status_code==400


def test_public_mutations_remain_blocked_after_allowlist_fix():
    client=create_mock_app().test_client()
    resp=client.post("/api/ai/v1/train",json={"repository":DEMO})
    assert resp.status_code==403
    assert resp.json["status"]=="FAILED"


def test_deployed_expected_allowlist_normalizes_exact_repo():
    config={
        "PUBLIC_DEMO_MODE":"1",
        "RCA_PROVIDER":"none",
        "CI_CALLBACK_ENABLED":"0",
        "FLASK_DEBUG":"0",
        "CORS_ORIGINS":"https://cloud-bytexl.vercel.app",
        "AI_ALLOWED_REPOSITORIES":f"{DEMO},IshitaNainwal/devops-exercises",
        "DATABASE_URL":"postgresql://reader:test-password@db.example.invalid/neondb?sslmode=require",
    }
    assert validate_environment(config)=={DEMO, EXERCISES}


@pytest.mark.parametrize("first,second", [(DEMO, EXERCISES), (EXERCISES, DEMO)])
def test_public_latest_never_reaches_unscoped_handler(first, second):
    app = create_mock_app()

    @app.get("/api/github/repository/latest")
    def latest():
        pytest.fail("Public latest must not inspect memory or fall back to PostgreSQL")

    client = app.test_client()

    def assert_latest_blocked():
        for repo in (None, first, second, "unapproved/repo"):
            query = {} if repo is None else {"repository": repo}
            for method in ("GET", "HEAD", "OPTIONS"):
                assert client.open("/api/github/repository/latest", method=method, query_string=query).status_code == 403

    assert_latest_blocked()
    for repo in (first, second):
        assert client.post("/api/github/repository", json={"url": f"https://github.com/{repo}"}).status_code == 200
        assert_latest_blocked()


def test_universal_scan_is_opt_in_rate_limited_and_does_not_authorize_ai(monkeypatch):
    from backend.ai_intelligence.api import register_ai

    repo_url = "https://github.com/octocat/Hello-World"
    assert create_mock_app().test_client().post("/api/github/repository", json={"url": repo_url}).status_code == 403
    monkeypatch.setenv("PUBLIC_REPOSITORY_SCAN_ENABLED", "1")
    monkeypatch.setenv("PUBLIC_DEMO_MODE", "1")
    monkeypatch.setenv("AI_ALLOWED_REPOSITORIES", DEMO)
    monkeypatch.setattr("backend.hosting.PUBLIC_SCAN_REQUESTS", 2)
    app = create_mock_app()

    def no_database():
        pytest.fail("Unapproved AI history must not query the database")

    register_ai(app, no_database)
    client = app.test_client()
    assert client.post("/api/github/repository", json={"url": repo_url}).status_code == 200
    assert client.post("/api/github/file", json={"url": repo_url}).status_code == 200
    limited = client.post("/api/github/repository", json={"url": repo_url})
    assert limited.status_code == 429 and "Retry-After" in limited.headers
    assert client.post("/api/github/repository", json={"url": repo_url},
                       environ_overrides={"REMOTE_ADDR": "192.0.2.2"}).status_code == 200
    overview = client.get("/api/ai/v1/overview?repository=octocat/Hello-World")
    assert overview.status_code == 404
    assert overview.json["code"] == "AI_HISTORY_UNAVAILABLE"
    assert "data" not in overview.json
    assert client.post("/api/ai/v1/train", json={"repository": "octocat/Hello-World"}).status_code == 403
    assert client.get("/api/github/repository/latest").status_code == 403


def test_inflight_requests_are_bounded_and_identical_scans_are_rejected(monkeypatch):
    from concurrent.futures import ThreadPoolExecutor
    from threading import Event

    monkeypatch.setenv("PUBLIC_REPOSITORY_SCAN_ENABLED", "1")
    monkeypatch.setattr("backend.hosting.PUBLIC_SCAN_CONCURRENCY", 1)
    app = Flask(__name__)
    register_public_demo(app, None, {DEMO, EXERCISES})
    entered, release = Event(), Event()

    @app.post("/api/github/repository")
    def analyze():
        entered.set()
        assert release.wait(5)
        return jsonify(status="SUCCESS")

    def scan(repo):
        return app.test_client().post("/api/github/repository", json={"url": f"https://github.com/{repo}"})

    with ThreadPoolExecutor(max_workers=1) as pool:
        try:
            first = pool.submit(scan, DEMO)
            assert entered.wait(5)
            assert scan(DEMO.upper()).status_code == 409
            assert scan(EXERCISES).status_code == 503
        finally:
            release.set()
        assert first.result(timeout=5).status_code == 200
    assert scan(EXERCISES).status_code == 200
