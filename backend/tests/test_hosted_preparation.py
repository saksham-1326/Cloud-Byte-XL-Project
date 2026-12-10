import importlib,logging
import pytest
from flask import Flask
from backend.database import configuration
from backend.hosting import validate_environment,register_public_demo,SafeLogFilter

def env():return dict(PUBLIC_DEMO_MODE='1',CORS_ORIGINS='https://demo.vercel.app',AI_ALLOWED_REPOSITORIES='o/r',DATABASE_URL='postgresql://reader:example-password@db.example.invalid/app?sslmode=require')

def test_hosted_config_uses_URL_and_requires_TLS():
    assert configuration(env())['dbname']=='app'
    assert validate_environment(env())=={'o/r'}
    for update in [{'CORS_ORIGINS':'*'},{'CORS_ORIGINS':'http://localhost:5173'},{'RCA_PROVIDER':'gemini'},{'CI_CALLBACK_ENABLED':'1'},{'FLASK_DEBUG':'1'},{'PUBLIC_DEMO_MODE':'0'},{'AI_ALLOWED_REPOSITORIES':''},{'DB_SSLMODE':'disable'}]:
        with pytest.raises(ValueError):validate_environment({**env(),**update})

@pytest.mark.parametrize("value", [None, "o/r,,other/repo", "https://github.com/o/r", "o/.."])
def test_public_allowlist_rejects_missing_or_invalid_entries(value):
    settings = env()
    if value is None:
        settings.pop("AI_ALLOWED_REPOSITORIES")
    else:
        settings["AI_ALLOWED_REPOSITORIES"] = value
    with pytest.raises(ValueError):
        validate_environment(settings)


def test_local_latest_keeps_memory_and_database_recovery(monkeypatch):
    from unittest.mock import MagicMock

    module = importlib.import_module("backend.app")
    monkeypatch.delenv("PUBLIC_DEMO_MODE", raising=False)
    database = MagicMock()
    monkeypatch.setattr(module, "get_db_connection", database)
    client = module.app.test_client()

    monkeypatch.setattr(module, "latest_github_repository", {"status": "SUCCESS", "repository": {"name": "memory"}})
    assert client.get("/api/github/repository/latest").json["repository"]["name"] == "memory"
    database.assert_not_called()

    monkeypatch.setattr(module, "latest_github_repository", None)
    cursor = database.return_value.cursor.return_value.__enter__.return_value
    cursor.fetchone.return_value = ("database", "https://github.com/fixture/database", "main")
    restored = client.get("/api/github/repository/latest")
    assert restored.status_code == 200 and restored.json["restoredFromDatabase"]
    assert restored.json["repository"]["name"] == "database"
    cursor.fetchone.return_value = None
    assert client.get("/api/github/repository/latest").status_code == 404


def test_invalid_connection_does_not_expose_secret():
    with pytest.raises(ValueError,match='Invalid DATABASE_URL'):configuration({'DATABASE_URL':'postgresql://secret:password@host:bad/db'})

def test_public_gate_blocks_all_unapproved_routes_before_service_work():
    a=Flask(__name__);register_public_demo(a,lambda: (_ for _ in ()).throw(AssertionError('no SQL')),{'o/r'})
    client=a.test_client()
    for path in ['/webhook','/api/ci/status','/api/ai/v1/train','/api/ai/v1/predictions','/api/ai/v1/rca','/api/ai/v1/webhook','/api/ai/v1/rca/x/verify']:
        assert client.post(path,json={}).status_code==403
    assert client.get('/api/database/test').status_code==403
    assert client.get('/healthz').status_code==200
    assert client.get('/readyz').status_code==503
    assert client.post('/api/github/repository',json={'url':'https://github.com/other/private'}).status_code==403
    assert client.post('/api/github/repository',json={'url':'https://github.com/o/r?token=anything'}).status_code==400

def test_public_AI_reads_without_admin_but_mutations_are_denied(monkeypatch):
    from backend.ai_intelligence.api import register_ai
    monkeypatch.setenv('PUBLIC_DEMO_MODE','1');monkeypatch.setenv('AI_ALLOWED_REPOSITORIES','o/r')
    a=Flask(__name__);register_ai(a,lambda:None)
    monkeypatch.setattr(a.extensions['ai_intelligence'].store,'runs',lambda repo:[])
    client=a.test_client()
    assert client.get('/api/ai/v1/runs?repository=o/r',base_url='https://api.example.invalid').status_code==200
    assert client.post('/api/ai/v1/train',json={'repository':'o/r'}).status_code==403
    assert client.get('/api/ai/v1/tasks/anything?repository=o/r').status_code==403
    a.extensions['ai_intelligence'].executor.shutdown(wait=True)

def test_public_repository_analysis_never_attempts_persistence(monkeypatch):
    from backend.app import app
    module=importlib.import_module('backend.app');monkeypatch.setenv('PUBLIC_DEMO_MODE','1')
    responses={'/repos/o/r':dict(id=1,name='r',full_name='o/r',private=False,visibility='public',html_url='https://github.com/o/r',default_branch='main',owner={'login':'o'}),'/repos/o/r/commits/main':{'sha':'a'*40},'/repos/o/r/languages':{},'/repos/o/r/git/trees/'+'a'*40+'?recursive=1':{'tree':[],'truncated':False},'/repos/o/r/commits?per_page=10':[],'/repos/o/r/contributors?per_page=10':[]}
    monkeypatch.setattr(module,'latest_github_repository',None)
    monkeypatch.setattr(module,'github_request',lambda path:responses[path])
    monkeypatch.setattr(module,'save_github_repository',lambda repo:(_ for _ in ()).throw(AssertionError('write attempted')))
    response=app.test_client().post('/api/github/repository',json={'url':'https://github.com/o/r'})
    assert response.status_code==200 and 'read-only' in response.json['databaseWarning']
    assert 'databaseId' not in response.json['repository']
    assert module.latest_github_repository is None
    assert app.test_client().get('/api/github/repository/latest').status_code == 403
    for unapproved_metadata in ({'private': True}, {'visibility': 'internal'}, {'visibility': None}, {'full_name': 'other/repo'}):
        original = responses['/repos/o/r']
        responses['/repos/o/r'] = {**original, **unapproved_metadata}
        for path in ('/api/github/repository', '/api/github/file'):
            blocked = app.test_client().post(path, json={'url': 'https://github.com/o/r', 'path': 'README.md'})
            assert blocked.status_code == 403
        responses['/repos/o/r'] = original

def test_log_filter_removes_configured_secret(monkeypatch):
    monkeypatch.setenv('DATABASE_URL','postgresql://user:private-password@host/db')
    record=logging.LogRecord('test',logging.ERROR,'',1,'failed %s',( 'postgresql://user:private-password@host/db',),None)
    SafeLogFilter().filter(record);assert 'private-password' not in record.getMessage()

def test_real_wsgi_entrypoint_CORS_and_route_gate_without_external_calls():
    import os,subprocess,sys
    child={**os.environ,**env(),'DB_SSLMODE':'require','PYTHON_DOTENV_DISABLED':'1',
           'RCA_PROVIDER':'none','CI_CALLBACK_ENABLED':'0','FLASK_DEBUG':'0'}
    code="""
from backend.wsgi import app
c=app.test_client()
r=c.get('/healthz',headers={'Origin':'https://demo.vercel.app'})
assert r.status_code==200 and r.headers['Access-Control-Allow-Origin']=='https://demo.vercel.app'
assert 'Access-Control-Allow-Origin' not in c.get('/healthz',headers={'Origin':'https://unapproved.example.invalid'}).headers
assert c.post('/api/ai/v1/train',json={}).status_code==403
assert c.post('/api/github/repository',json={'url':'https://github.com/other/repo'}).status_code==403
assert c.get('/api/database/test').status_code==403
assert not app.debug
"""
    subprocess.run([sys.executable,'-c',code],env=child,check=True,capture_output=True,timeout=30)


@pytest.mark.parametrize(("upstream", "headers", "expected", "seconds"), [
    (301, {}, 409, None),
    (401, {}, 502, None),
    (403, {"X-RateLimit-Remaining":"0", "X-RateLimit-Reset":"1030"}, 429, 30),
    (429, {"Retry-After":"17", "X-RateLimit-Remaining":"0", "X-RateLimit-Reset":"1008"}, 429, 17),
    (403, {}, 429, 60),
    (409, {}, 422, None),
])
def test_hosted_github_errors_are_safe_and_never_redirect(monkeypatch, upstream, headers, expected, seconds):
    from io import BytesIO
    from urllib.error import HTTPError
    from backend.ai_intelligence.github import NoGitHubRedirects

    monkeypatch.setenv("PUBLIC_DEMO_MODE", "1")
    monkeypatch.setenv("GITHUB_TOKEN", "fixture-privileged-credential")
    monkeypatch.setenv("GITHUB_PUBLIC_SCAN_TOKEN", "fixture-public-credential")
    module = importlib.import_module("backend.app")
    monkeypatch.setattr(module, "_public_retry_until", 0)
    monkeypatch.setattr(module, "time", lambda: 1000)
    now = [100]
    monkeypatch.setattr(module, "monotonic", lambda: now[0])
    calls = []

    def opener(handler):
        assert isinstance(handler, NoGitHubRedirects)

        class FakeOpener:
            def open(self, req, timeout):
                assert req.host == "api.github.com"
                assert req.unredirected_hdrs["Authorization"] == "Bearer fixture-public-credential"
                assert handler.redirect_request(req, None, 301, "", {}, "https://other.invalid") is None
                calls.append(req)
                body = BytesIO(b"secondary rate limit, fixture-public-credential")
                raise HTTPError(req.full_url, upstream, "fixture-public-credential", headers, body)

        return FakeOpener()

    monkeypatch.setattr(module.urllib.request, "build_opener", opener)
    client = module.app.test_client()
    routes = ("/api/github/repository", "/api/github/file")
    data = {"url":"https://github.com/octocat/Hello-World", "path":"README"}
    for endpoint in routes:
        result = client.post(endpoint, json=data)
        assert result.status_code == expected
        assert "fixture-public-credential" not in result.get_data(as_text=True)
        if seconds is not None:
            assert result.headers["Retry-After"] == str(seconds)
    assert len(calls) == (1 if seconds is not None else 2)
    if seconds is not None:
        now[0] += seconds
        assert client.post(routes[0], json=data).status_code == 429
        assert len(calls) == 2


def test_hosted_scan_token_is_never_sent_to_raw_host_or_replaced_by_privileged_token(monkeypatch):
    module = importlib.import_module("backend.app")
    monkeypatch.setenv("PUBLIC_DEMO_MODE", "1")
    monkeypatch.setenv("GITHUB_PUBLIC_SCAN_TOKEN", "fixture-scan-credential")
    monkeypatch.setenv("GITHUB_TOKEN", "fixture-privileged-credential")
    monkeypatch.setattr(module, "_public_retry_until", 0)
    headers = []

    def read(req, *_args, **_kwargs):
        headers.append((req.host, req.get_header("Authorization")))
        return b'{}'

    monkeypatch.setattr(module, "read_public_github", read)
    assert module.github_request("/repos/example/test") == {}
    module._raw_github_text("example", "test", "a"*40, "README")
    monkeypatch.delenv("GITHUB_PUBLIC_SCAN_TOKEN")
    assert module.github_request("/repos/example/test") == {}
    assert headers == [
        ("api.github.com", "Bearer fixture-scan-credential"),
        ("raw.githubusercontent.com", None),
        ("api.github.com", None),
    ]


@pytest.mark.parametrize("resource", ["scan", "preview"])
def test_hosted_oversized_repository_or_preview(monkeypatch, resource):
    monkeypatch.setenv("PUBLIC_DEMO_MODE", "1")
    module = importlib.import_module("backend.app")

    def github(path):
        if path == "/repos/octocat/Hello-World":
            return {"full_name":"octocat/Hello-World", "private":False, "visibility":"public", "default_branch":"main"}
        if "/git/trees/" in path:
            return {"truncated":True}
        if "/contents/" in path:
            return {"type":"file","size":module.PUBLIC_PREVIEW_MAX_BYTES+1}
        if path.endswith("/languages"):
            return {}
        return {"sha":"a"*40}

    monkeypatch.setattr(module, "github_request", github)
    route = "/api/github/repository" if resource == "scan" else "/api/github/file"
    response = module.app.test_client().post(route, json={"url":"https://github.com/octocat/Hello-World","path":"README"})
    assert response.status_code == 413


def test_workflow_write_permissions_are_reported_as_a_finding(monkeypatch):
    module = importlib.import_module("backend.app")
    path = ".github/workflows/ci.yml"
    content = "name: CI\npermissions:\n  contents: write\n"
    monkeypatch.setattr(module, "_raw_github_text", lambda *_args: content)
    result = module.analyze_repository("/repos/fixture/repository", "main", [{"path": path}], commit_sha="a"*40)
    issue = next(item for item in result["issues"] if "workflow requests write permissions" in item["title"])
    assert issue["file"] == path and issue["severity"] == "medium"
