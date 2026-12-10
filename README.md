# Cloud-ByteXL

Final end-to-end verification, actual browser evidence, regression results and remaining demonstration limitations are recorded in [docs/FINAL_PROJECT_VERIFICATION.md](docs/FINAL_PROJECT_VERIFICATION.md). Report downloads now retain the analyzed file inventory and measured scan duration. New RCA distinguishes recognizable ESLint diagnostics from pytest failures and leaves tolerated or ambiguous failures uncertain; historical saved reports are preserved. See that dated report before claiming submission readiness or prospective AI accuracy.

**AI-Powered DevOps Intelligence Platform**

Understand what changed, why a pipeline failed, and what historical workflow data can tell you about the next run. Cloud-ByteXL brings repository analysis, evidence-grounded failure diagnosis, experimental failure prediction, and durable CI status persistence into a Flask/PostgreSQL backend with a React dashboard.

[![Cloud-ByteXL CI](https://github.com/saksham-1326/Cloud-Byte-XL-Project/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/saksham-1326/Cloud-Byte-XL-Project/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1-000000?logo=flask&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-4169E1?logo=postgresql&logoColor=white)
![React](https://img.shields.io/badge/React-19-149ECA?logo=react&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-8-646CFF?logo=vite&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-4-06B6D4?logo=tailwindcss&logoColor=white)
![scikit-learn](https://img.shields.io/badge/ML-scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![Docker](https://img.shields.io/badge/Containers-Docker-2496ED?logo=docker&logoColor=white)
![Gemini](https://img.shields.io/badge/RCA-Gemini_API-8E75B2?logo=googlegemini&logoColor=white)

**Verified checkpoint — November 20, 2026:** [174 backend tests passed on `main`](https://github.com/saksham-1326/Cloud-Byte-XL-Project/actions/runs/44762894885), including PostgreSQL 17, migration upgrades, callback persistence after a Flask restart, and Docker verification. This checkpoint belongs to merge commit [`a476582`](https://github.com/saksham-1326/Cloud-Byte-XL-Project/commit/a4765826fa8526b97c159ac3b93d2b65bb993ebb); it is not a permanent test-count or model-accuracy claim.

> **Project status:** Published main contains the verified PR #6 integration. This revision contains the Figma/TypeScript frontend replacement; local browser acceptance passed at all four requested widths. CI for this revision and hosted deployment require separate verification. Prediction remains experimental, with zero verified prospective predictions; external callback delivery and live observation remain disabled. Historical demo/RCA data remain separate from independent human verification. See the [post-merge AI verification](docs/AI_VERIFICATION_20261123.md) for actual candidate results, observation preflight and remaining approval requirements. Deployment remains separately gated.

**Explore:** [Overview](#project-overview) · [Features](#key-features) · [Prediction](#ai-feature-1--pipeline-failure-prediction) · [RCA](#ai-feature-2--root-cause-analysis) · [Architecture](#system-architecture) · [Setup](#installation-and-setup) · [Testing](#testing-and-cicd) · [Callbacks](#durable-ci-callbacks) · [Technical contributions](#final-year-project-context-and-technical-contributions)

## Project Overview

A failed CI run often leaves developers switching between source changes, workflow steps, job logs, deployment records, and local assumptions. A red status alone does not establish whether tests failed, a dependency was missing, or a later reporting command obscured the original problem.

Cloud-ByteXL combines four complementary capabilities:

1. **Repository context:** inspect source, configuration, infrastructure declarations, and static security findings.
2. **Historical workflow intelligence:** collect GitHub Actions executions, attempts, jobs, steps, and available failed-job logs.
3. **Failure explanation:** extract traceable evidence and produce a rule-based or provider-assisted root-cause report.
4. **Experimental prediction and durable status:** evaluate pre-execution failure risk separately from actual outcomes, and persist authenticated terminal callbacks against an explicitly associated deployment.

The project is an engineering prototype with measurable backend verification. It does not claim production deployment, autonomous remediation, or proven model generalization.

## Key Features

| Capability | Status | What exists today |
| --- | --- | --- |
| GitHub repository analysis | Implemented | Repository connection, metadata/source retrieval, file inventory, technology detection, heuristic health scores, findings, and recommendations. |
| Infrastructure and security inspection | Implemented, static | Evidence from Docker, GitHub Actions, Kubernetes, Terraform, CloudFormation/SAM, Bicep, and related configuration. Checks include permissive ingress, wildcard permissions, runtime users, moving image/action references, and possible committed credentials. |
| React dashboard | Figma replacement; local browser acceptance passed | React/TypeScript pages preserve Flask repository analysis, findings, historical AI history, metrics and inline RCA evidence. Replacement layouts, all 12 destinations and authentic source previews passed at 1440/1024/768/390px locally. |
| Actions history collection | Implemented | Incremental ingestion by repository/run/attempt, historical commit/configuration snapshots, log redaction, and explicit handling of inaccessible logs. |
| Root-cause analysis | Implemented, bounded validation | Deterministic diagnostics, optional Gemini/OpenAI providers, evidence citations, local validation guards, stored reports, and human-review APIs. |
| Pipeline failure prediction | Experimental | Baseline/model comparison, chronological backtests, queued-run inference safeguards, and future-outcome matching. |
| Durable CI callbacks | Implemented and tested locally/in CI | Mandatory authentication, repository allowlist, explicit run/deployment binding, transactional receipts, idempotency, and restart persistence. External delivery remains disabled. |
| Frontend/Figma integration and public callback deployment | Figma replacement; external delivery disabled | The new Figma design is integrated in this revision. Public callbacks and cloud deployment require separate approval. |

Repository security checks are heuristics over bounded source inspection. They are not a complete secret scanner, dependency-vulnerability service, live cloud-account audit, or compliance certification. Inferred architecture and health scores describe repository evidence, not verified running infrastructure.

### Backend API surface

| Area | Selected routes |
| --- | --- |
| Health and database | `GET /`, `GET /api/database/test`, `GET /api/database/stats` |
| Repository analysis | `POST /api/github/repository`, `GET /api/github/repository/latest`, `POST /api/github/file` |
| Existing deployment history | `GET /api/deployments`, `GET /api/deployment-logs`, `GET /api/deployments/<deployment_id>/logs`, `GET /api/failures` |
| AI reads | `GET /api/ai/v1/overview`, `/runs`, `/models`, `/predictions`, `/outcomes`, `/evaluation`, `/rca` |
| AI work submission | `POST /api/ai/v1/sync`, `/train`, `/predictions`, `/rca`; poll `GET /api/ai/v1/tasks/<task_id>` |
| Human review | `POST /api/ai/v1/rca/<report_id>/verify` |
| Signed workflow observation | `POST /api/ai/v1/webhook` |
| Durable callbacks | `POST /api/ci/v1/status`, `GET /api/ci/v1/receipts/<receipt_id>` |

Short AI route suffixes in the table share the `/api/ai/v1` prefix. AI requests identify the repository with `repository=owner/repository` in a query or JSON body. Submission routes return HTTP 202 and a durable task ID. Local AI administration is restricted to trusted loopback requests when no administrator token is set; configured administration uses `X-AI-Admin`. The signed workflow webhook and bearer-authenticated callback endpoint have separate authorization rules.

## AI Feature 1 — Pipeline Failure Prediction

**Problem:** Can information available before execution help prioritize attention to a queued workflow without looking at its eventual result?

### Historical data and features

The collector reads GitHub Actions history and fetches commit/configuration snapshots at each run's exact SHA. Feature engineering includes:

- Changed-file counts, additions/deletions, and dependency/Docker/workflow change indicators.
- Historical workflow configuration availability and line count.
- Earlier completed same-workflow failure rates, failure streaks, and duration statistics.
- Trigger type, workflow identity, and UTC prediction-time hour/weekday.

Target logs, failed jobs, target duration/conclusion, and contemporary security scores are excluded. Same-commit siblings are excluded from historical context. Training uses first attempts and labels only `success` and `failure`; cancelled, timed-out, skipped, and other conclusions are not silently relabeled.

### Models and evaluation

The implementation compares **DummyClassifier**, **Logistic Regression**, and a small **Random Forest** using scikit-learn. `DictVectorizer` and train-only standardization form the preprocessing pipeline. Chronological 60/20/20 partitions purge overlapping commits, and outcome-availability checks reduce temporal leakage. Validation selects the model and decision threshold; the test interval evaluates every comparator.

Reported measures include precision, recall, F1, confusion matrix, accuracy, PR-AUC/ROC-AUC where defined, Brier score, and descriptive calibration bins. Undefined metrics remain unavailable. Insufficient independent samples or class diversity produce `insufficient_data`, not an invented probability.

### Predictions versus outcomes

Live shadow prediction requires GitHub to report the exact attempt as **queued**. The backend fetches the run itself, collects as-of features, and rechecks its status/SHA/attempt before saving a prediction. Completion synchronization matches persisted decisions with real outcomes and checks prediction timing against job start time.

Historical backtests and genuine live predictions are stored separately. A retrospective backtest must never be presented as a prediction made before that historical run. Model artifacts are server-owned, versioned, and hash-checked before loading.

**Prospective verification boundary:** the November 20, 2026 read-only audit of this project's local PostgreSQL records found **zero persisted shadow predictions** and therefore no matched prospective outcomes. Its 12 stored predictions were historical backtests across two model versions. Queued-run checks and outcome matching are implemented and regression-tested, but that is not a demonstrated real-world prospective evaluation. Fast workflows may not provide a usable queued window.

The latest stored model using feature version `prequeue-v2-utc-standardized` selected Logistic Regression from the three comparators. Its recorded historical evaluation was:

| Local registry evidence | Recorded value |
| --- | --- |
| Eligible historical runs / train / validation / test | 27 / 16 / 5 / 6 |
| Held-out historical accuracy | 0.50 |
| Held-out failure precision / recall / F1 | 0.00 / 0.00 / 0.00 |
| Probability calibration | Not fitted; descriptive bins and Brier score only |

These values were read from the existing local model registry and matched its generated evaluation artifact; the fitted model artifact also matched its stored SHA-256 digest. They describe **six held-out runs**, not production performance or a version-controlled benchmark dataset. The data is repository-specific and includes deliberately induced failures. No probability-calibration fitting step is implemented, and no calibrated probability or guaranteed prediction coverage is claimed. See [the implementation](backend/ai_intelligence/ml.py) and [AI verification notes](backend/AI_INTELLIGENCE.md).

## AI Feature 2 — Root-Cause Analysis

**Problem:** Explain the failed command using evidence, while distinguishing primary failure from subsequent cleanup or status-reporting errors.

The implemented flow is:

1. Retrieve job/step metadata and available failed-job logs through the read-only GitHub Actions client.
2. Redact configured secrets and common credential patterns before storing or sending evidence.
3. Normalize logs, preserve source line references, and extract command frames, process exits, test summaries, and diagnostic messages.
4. Generate a deterministic evidence-rule diagnosis, or request structured output from an explicitly configured provider.
5. Validate schema, failed-step identity, evidence citations, category indicators, and bounded factual constraints. Reject unsupported claims rather than silently replacing the provider's answer.
6. Persist accepted reports in PostgreSQL with their engine/model and human-verification status.

Secret redaction is best effort over configured values and recognized patterns; it is not proof that every possible sensitive value has been removed. The evidence and semantic guards are similarly bounded.

Supported categories cover intentional workflow termination, test/dependency/compiler failures, Docker/Kubernetes/workflow configuration issues, missing environment variables, authentication/permission failures, network/service failures, and `insufficient_evidence`.

### Gemini and verification status

The recorded November 15, 2026 checkpoint used **`gemini-3.5-flash-lite`**, which also remained the configured local model at this README's review. Saved generation/audit records and committed response fixtures document four fresh responses. An **agent assessment against frozen expectations** judged the primary cause/category correct on all four previously examined cases, while one response was rejected by the final guard for an unsupported secondary claim. These are recorded historical results, not fresh provider calls made during this fact-check, independent human judgments, or a production accuracy benchmark.

The November 20 local database audit found six stored Gemini-grounded reports, four failed-job records with stored log text, and **zero human-review submissions** for this project. All 21 stored RCA reports, including evidence-rule reports, were marked `unverified`. These aggregate records support persistence and historical use; they do not establish present model availability, complete secret redaction, or general diagnostic accuracy.

Gemini requests use bounded evidence, structured JSON output, and no tool execution, automatic provider fallback, or automatic retry. `RCA_PROVIDER=none` runs clearly labeled evidence rules with no LLM call. An OpenAI provider is also implemented but is not required for setup or CI.

Human review records category, step, evidence, fix, and unsupported-claim judgments. Reviewer identities are self-reported local-admin identifiers; agreement requires multiple reviewers and does not prove reviewer independence. Local guards are bounded pattern checks, not general semantic proof. See [RCA code](backend/ai_intelligence/rca.py), [fact validation](backend/ai_intelligence/rca_facts.py), and [the recorded evaluation](backend/AI_INTELLIGENCE.md).

## System Architecture

```mermaid
flowchart LR
    Repository["GitHub repository"] -->|push or pull request| Actions["GitHub Actions"]
    Actions --> History["Actions history, jobs and logs"]
    Dashboard["React and Vite dashboard"] -->|repository REST requests| API
    Repository -->|requested source and metadata| API
    History -->|read-only API collection| API

    subgraph Backend["Flask backend"]
        API["Repository and AI APIs"]
        ML["Experimental ML failure prediction"]
        RCA["Evidence extraction and RCA validation"]
        Callback["Authenticated durable callback endpoint"]
        API --> ML
        API --> RCA
    end

    API -->|history, tasks and snapshots| Database[("PostgreSQL")]
    ML -->|models, predictions and outcomes| Database
    RCA -->|accepted reports and reviews| Database
    RCA -.->|"optional structured request"| Gemini["Gemini API"]
    Gemini -.->|"structured response"| RCA
    Actions -.->|"CI-local verification only; external delivery disabled"| Callback
    Callback -->|atomic deployment update and receipt| Database
```

The dotted callback path is exercised by isolated sender/Flask/PostgreSQL tests inside CI. It does **not** represent a deployed public endpoint. Durable callback association is provisioned by trusted local administration. The optional signed workflow-observation route is separate from durable status delivery; no public webhook or tunnel is provisioned by this repository setup.

## Technology Stack

| Layer | Technologies in the repository |
| --- | --- |
| Frontend | React 19, TypeScript 5.9, Vite 8, Tailwind CSS 4; existing Lucide-based contract helpers |
| Backend | Python 3.13, Flask, Flask-CORS, python-dotenv |
| Storage | PostgreSQL; psycopg 3 with binary distribution |
| Machine learning | scikit-learn, NumPy, joblib |
| RCA | Deterministic Python evidence rules, optional Gemini Developer API or OpenAI Responses API, jsonschema |
| Verification | pytest, saved fixtures/mocks, PostgreSQL 17 integration tests |
| Delivery tooling | GitHub Actions and a Python 3.13 Docker image |

AWS, Azure, and Kubernetes configuration may be recognized in analyzed repositories; that does not mean Cloud-ByteXL is deployed to those services. Backend dependencies are defined in [requirements.txt](backend/requirements.txt); frontend dependencies are defined in [frontend-app/package.json](frontend-app/package.json).

## Installation and Setup

### Prerequisites

- Git and Python **3.13** for the verified backend environment.
- Node.js satisfying Vite's checked-in engine requirement: `^20.19.0 || >=22.12.0`, with npm.
- A local PostgreSQL server and its `psql`, `createuser`, and `createdb` command-line tools. PostgreSQL **17** is the verified CI version.
- Docker is optional for container checks and disposable database testing.

The commands below use **Windows PowerShell** from the repository root. The explicit virtual-environment interpreter avoids requiring an activation-script policy change.

### Clone and install the backend

```powershell
git clone https://github.com/saksham-1326/Cloud-Byte-XL-Project.git Cloud-ByteXL
Set-Location Cloud-ByteXL
py -3.13 -m venv backend/venv
.\backend\venv\Scripts\python.exe -m pip install -r backend/requirements.txt
.\backend\venv\Scripts\python.exe -m pip check
```

### Configure a local database

For a new local installation, create an application role and database. These commands prompt for PostgreSQL credentials; reuse an existing working role/database instead if already configured.

```powershell
createuser --host=127.0.0.1 --username=postgres --pwprompt cloud_bytexl_app
createdb --host=127.0.0.1 --username=postgres --owner=cloud_bytexl_app bytexl
```

Create the environment file only if it does not already exist:

```powershell
if (-not (Test-Path backend/.env)) {
    Copy-Item backend/.env.example backend/.env
}
notepad backend/.env
```

Set `DB_HOST=127.0.0.1`, `DB_PORT=5432`, `DB_NAME=bytexl`, `DB_USER=cloud_bytexl_app`, and your local `DB_PASSWORD`. Start with `RCA_PROVIDER=none` and `CI_CALLBACK_ENABLED=0`. The backend loads `backend/.env` independently of the current working directory; existing process environment values take precedence.

Apply the checked-in migrations:

```powershell
.\backend\venv\Scripts\python.exe -m backend.ai_intelligence.cli migrate
```

**Fresh database:** `python -m backend.bootstrap --confirm-database <new-database-name>` now initializes the five original application tables from checked-in schema only and applies existing migrations 001–005 transactionally. It requires an explicitly identified empty database or its own matching bootstrap receipt; existing nonempty legacy databases are rejected. No historical records are copied. See [hosted setup and dedicated reader creation](docs/VERCEL_RENDER_DEPLOYMENT.md#clean-postgresql-initialization--no-legacy-dump-needed). Existing databases continue to use the additive AI migration command; do not bootstrap them.

### Start the backend on loopback

```powershell
.\backend\venv\Scripts\python.exe -m flask --app backend.app run --host 127.0.0.1 --port 5000 --no-reload --no-debugger
```

In another terminal, check the HTTP endpoint:

```powershell
Invoke-RestMethod http://127.0.0.1:5000/
```

The root HTTP check proves server startup, not database persistence. `GET /api/database/test` checks database connectivity. The loopback command above deliberately avoids publishing the server on all network interfaces.

### Start the existing React frontend

In a separate PowerShell terminal at the repository root:

```powershell
npm ci --prefix frontend-app
npm run dev --prefix frontend-app -- --host 127.0.0.1 --port 5173 --strictPort
```

Open [http://127.0.0.1:5173](http://127.0.0.1:5173). The frontend defaults to the backend at `http://127.0.0.1:5000`; `VITE_API_BASE_URL` can override that public API base URL before Vite starts. Never place GitHub, database, provider, or administrator secrets in a `VITE_*` variable.

To build the frontend package:

```powershell
# Public build setting only; replace fixture with the approved Render origin.
$env:VITE_API_BASE_URL = 'https://backend.example.invalid'
npm run build --prefix frontend-app
Remove-Item Env:VITE_API_BASE_URL
```

The dedicated AI dashboard and required styles are committed in `frontend-app`. Repository-root experimental Node files are not required. Authentic demo records, credentials and model binaries remain local/private; a fresh clone alone does not recreate that populated demo.

### Work with AI history through the CLI

After migrations and GitHub access are configured, these commands synchronize read-only workflow history and train an experimental model; they do not trigger Actions runs or request an LLM response:

```powershell
.\backend\venv\Scripts\python.exe -m backend.ai_intelligence.cli sync --repository saksham-1326/Cloud-Byte-XL-Project
.\backend\venv\Scripts\python.exe -m backend.ai_intelligence.cli train --repository saksham-1326/Cloud-Byte-XL-Project
```

The CLI also supports `rca` and `worker`. RCA can contact the selected provider when enabled, so it is not part of the default setup or CI. The API persists asynchronous tasks; the worker command recovers queued or expired-leased tasks after restarts. See [AI setup and operational notes](backend/AI_INTELLIGENCE.md) for the full interface.

## Environment Configuration

Use [backend/.env.example](backend/.env.example) as the template. All values below describe configuration, not bundled credentials. **Never commit `.env`, tokens, API keys, or database passwords.**

| Variable | Requirement and purpose |
| --- | --- |
| `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` | Required for database-backed features. Configure a local application role; there is no hardcoded password fallback. |
| `GITHUB_TOKEN` | Optional for some public metadata; Actions log access and private repositories require suitable repository/Actions read permissions. Keep it server-side. |
| `RCA_PROVIDER` | `none` by default for deterministic evidence rules; `gemini` or `openai` explicitly selects a provider. |
| `RCA_MODEL` | Required only for a selected LLM provider; there is no automatic model fallback. |
| `GEMINI_API_KEY` | Required only with `RCA_PROVIDER=gemini`. Use only the intended free-tier project configuration. |
| `OPENAI_API_KEY` | Required only with `RCA_PROVIDER=openai`; not needed for default setup or tests. |
| `AI_ALLOWED_REPOSITORIES` | Comma-separated repository identities. Required for remote AI access and signed workflow observation; also restricts local requests when configured. |
| `AI_ADMIN_TOKEN` | Optional for trusted loopback AI access; when set, AI requests require `X-AI-Admin`. Remote administration requires this token and an allowlist. |
| `GITHUB_WEBHOOK_SECRET` | Required only for the optional HMAC-signed `/api/ai/v1/webhook` integration. Do not provision a public webhook during local setup. |
| `CI_STATUS_TOKEN`, `CI_ALLOWED_REPOSITORIES` | Required to accept durable callbacks. Authentication is mandatory on the versioned endpoint. |
| `CI_CALLBACK_ENABLED` | Leave `0`. The sender is disabled by default and no external sender step exists in CI. |
| `CI_STATUS_URL` | Leave unset. No public callback URL or tunnel is needed for the verified workflow. |
| `FLASK_DEBUG` | Keep `0` for the documented setup. |
| `CORS_ORIGINS` | Optional server setting; defaults allow the documented local frontend ports. |
| `VITE_API_BASE_URL` | Optional frontend API address, not a secret. Defaults to `http://127.0.0.1:5000`. |

Safe baseline values are:

```dotenv
DB_HOST=127.0.0.1
DB_PORT=5432
DB_NAME=bytexl
DB_USER=cloud_bytexl_app
DB_PASSWORD=<your-local-database-password>
RCA_PROVIDER=none
CI_CALLBACK_ENABLED=0
FLASK_DEBUG=0
```

Gemini is optional. The recorded model selection was `RCA_PROVIDER=gemini` with `RCA_MODEL=gemini-3.5-flash-lite`. The code checks an explicit reviewed model allowlist, but that list does not prove account billing tier or available free quota. Preserve the project's free-tier-only policy, do not enable billing or substitute paid services, and treat quota/provider failures as errors. CI makes no live Gemini or OpenAI calls.

## Testing and CI/CD

The complete backend command is:

```powershell
.\backend\venv\Scripts\python.exe -m pytest backend/tests/ -v
```

Equivalently, with the virtual environment's Python active: `python -m pytest backend/tests/ -v`.

Database tests require explicit `AI_TEST_DATABASE=1` and the dedicated local database/role `cloud_bytexl_ci_test` / `cloud_bytexl_ci`. Without that opt-in, database tests skip; that is not equivalent to the complete verified checkpoint. Test configuration disables dotenv loading and blocks unmocked urllib HTTP calls. The sender/restart test intentionally runs separate processes that communicate only over literal loopback with temporary credentials.

### Optional disposable local PostgreSQL test service

Use a separate PowerShell terminal and a disposable Docker database, not your development database. Replace the password placeholder with a throwaway test value; it is unrelated to application credentials.

```powershell
$env:PYTHON_DOTENV_DISABLED = "1"
$env:AI_TEST_DATABASE = "1"
$env:DB_HOST = "127.0.0.1"
$env:DB_PORT = "55439"
$env:DB_NAME = "cloud_bytexl_ci_test"
$env:DB_USER = "cloud_bytexl_ci"
$env:DB_PASSWORD = "<disposable-test-password>"
$env:POSTGRES_PASSWORD = $env:DB_PASSWORD
docker run --detach --name cloud-bytexl-test-postgres --publish 127.0.0.1:55439:5432 --env POSTGRES_PASSWORD --env POSTGRES_USER=cloud_bytexl_ci --env POSTGRES_DB=cloud_bytexl_ci_test postgres:17
```

Wait until PostgreSQL reports readiness; repeat this check if startup is still in progress:

```powershell
docker exec cloud-bytexl-test-postgres pg_isready --username=cloud_bytexl_ci --dbname=cloud_bytexl_ci_test
```

Then, in that same terminal:

```powershell
.\backend\venv\Scripts\python.exe -m backend.ai_intelligence.cli migrate
.\backend\venv\Scripts\python.exe -m pytest backend/tests/ -v
```

After testing, remove only the disposable container created above and close the dedicated test terminal:

```powershell
docker rm --force cloud-bytexl-test-postgres
Remove-Item Env:POSTGRES_PASSWORD
Remove-Item Env:DB_PASSWORD
```

### What GitHub Actions verifies

The [Cloud-ByteXL CI workflow](.github/workflows/ci.yml) runs on pushes to `main` and pull requests targeting `main`. Its independent `test` backend job performs:

1. Start a health-checked PostgreSQL **17** service with isolated test credentials.
2. Set up Python **3.13**, install `backend/requirements.txt`, and run `pip check`.
3. Compile backend modules and explicitly apply migrations.
4. Run the complete backend suite, including deterministic AI/RCA fixtures and PostgreSQL integration tests.
5. Verify migration 005 upgrades a populated pre-005 schema without changing existing AI/deployment rows or prior migration checksums.
6. Exercise authenticated callbacks, concurrent/duplicate/conflicting deliveries, stale attempts, rollback, commit-time failure, database readback, and persistence across a real Flask process restart.
7. Build the Docker image, start the Flask container, poll its HTTP endpoint, and clean up the application and service containers.

The Docker HTTP smoke check is separate from PostgreSQL persistence verification. `.dockerignore` excludes secrets, local environments, logs, model artifacts, reports, and frontend files from the backend image context. Callback fixtures remove their temporary schemas and terminate their Flask processes; GitHub manages the disposable service container.

The separate `frontend` job uses Node.js **22**, caches npm by
`frontend-app/package-lock.json`, and runs these existing commands from
`frontend-app`: `npm ci`, `npm test`, `npm run lint`, and `npm run build`.
Each required step fails the job on error. The frontend job needs no running
backend/database, credentials or paid provider; model training, live prediction
and provider action flags are explicitly false. Frontend checks run independently
of the backend/PostgreSQL/Docker job. Run the same sequence locally from the
frontend directory; do not use the unrelated root package/lockfile.
The frontend lockfile includes the pinned Linux x64 native bindings for Rolldown
and Lightning CSS so clean Ubuntu builds do not depend on a Windows installation.

### Frontend dependency security gate

The [November 23 security assessment](docs/FRONTEND_SECURITY_GATE.md) traces the
eight original npm findings to development tooling and records their advisory
IDs, exposure and compatible fixes. The locally patched dependency graph reports
**zero full-audit and zero production-only vulnerabilities** after a clean
install. Vite is pinned to **8.2.4**, ESLint to **10.15.0**; React, Tailwind and
production dependency versions were unchanged at that historical checkpoint. The current local replacement separately migrates Tailwind and test tooling, as documented below. Twelve frontend tests, lint/build
and seven relevant Flask/API contracts pass. The security fix was pushed as
`c50f560fd507153ec7c24fc21ba27b6befe676c3`; both backend and frontend checks
passed on that head in [GitHub CI run 45139343901](https://github.com/saksham-1326/Cloud-Byte-XL-Project/actions/runs/45139343901).
Fresh full and production-only npm audits reported zero findings.
[PR #6](https://github.com/saksham-1326/Cloud-Byte-XL-Project/pull/6) merged at
`5612568d0a3a17fe9351cede46c5bcce440671b6`; [main CI run 45141514112](https://github.com/saksham-1326/Cloud-Byte-XL-Project/actions/runs/45141514112)
passed both backend and frontend jobs. No deployment or live observation followed.
Keep Vite on loopback and retain all existing AI evaluation/demo limitations.

**Documented backend checkpoint:** [174 passing tests and successful Docker checks](https://github.com/saksham-1326/Cloud-Byte-XL-Project/actions/runs/44762894885) on November 20, 2026, at `a476582`. This is a fixed historical checkpoint, not a claim that it is the latest run. No public Flask server, external PostgreSQL host, paid AI service, or live provider request is required.

## Durable CI Callbacks

`POST /api/ci/v1/status` requires a bearer token and an allowlisted repository. Its payload contains `repository`, `run_id`, `attempt`, `commit_sha`, `delivery_id`, `workflow`, `status`, `build`, `tests`, and `docker`.

Before delivery, a trusted local operator must use [the registration tool](backend/tools/register_ci_execution.py) to associate the exact workflow run, SHA, current attempt, and existing deployment. A callback cannot create that association or substitute the globally latest deployment.

The backend validates and locks the association, then updates the deployment and creates its receipt in one PostgreSQL transaction. Only after commit does it return `persisted: true`, a receipt UUID, execution identity, deployment ID, and canonical payload digest. The sender validates this acknowledgment rather than accepting an arbitrary HTTP 200.

- **Identical delivery replay:** return the same receipt without another state update.
- **Reused delivery ID with altered payload:** reject the conflict.
- **Different terminal delivery for an already finalized attempt:** reject it.
- **Wrong run, commit, or unregistered/stale attempt:** reject without updating another deployment.
- **Old exact replay after a newer attempt:** acknowledge the original receipt without reverting the newer result.
- **Database or commit failure:** return a safe error without acknowledging persistence. A retry uses the same delivery ID to resolve uncertainty.

`GET /api/ci/v1/receipts/<receipt_id>?repository=owner/repository` reads the stored receipt with the same authentication and repository authorization. The original `/api/ci/status` route remains compatible but retains legacy semantics and is not the durable-delivery contract.

**External HTTPS delivery is not deployed or verified and stays disabled.** Current verification is isolated loopback communication inside tests. Registration is trusted local administration, not GitHub OIDC verification; the legacy dashboard's in-memory status is not automatically populated by versioned receipts. See [the durable callback guide](backend/DURABLE_CI_CALLBACKS.md) and [CI verification notes](backend/CI_VERIFICATION.md).

## Screenshots

Screenshots and local frontend verification artifacts remain intentionally excluded from this PR. Publishing them requires separate approval.

## Project Structure

Selected version-controlled paths:

```text
Cloud-ByteXL/
├── README.md
├── Dockerfile
├── .dockerignore
├── .github/workflows/ci.yml
├── System_Architecture.md
├── backend/
│   ├── app.py
│   ├── ci_callbacks.py
│   ├── requirements.txt
│   ├── .env.example
│   ├── AI_INTELLIGENCE.md
│   ├── CI_VERIFICATION.md
│   ├── DURABLE_CI_CALLBACKS.md
│   ├── ai_intelligence/
│   │   ├── api.py
│   │   ├── cli.py
│   │   ├── collector.py
│   │   ├── github.py
│   │   ├── migrations.py
│   │   ├── ml.py
│   │   ├── rca.py
│   │   ├── rca_facts.py
│   │   ├── reviews.py
│   │   ├── service.py
│   │   └── store.py
│   ├── migrations/
│   │   ├── 001_ai_intelligence.sql
│   │   ├── 002_prediction_modes.sql
│   │   ├── 003_feature_versions.sql
│   │   ├── 004_rca_reviews.sql
│   │   └── 005_ci_callbacks.sql
│   ├── tests/
│   │   ├── conftest.py
│   │   ├── fixtures/
│   │   ├── test_ai_api_storage.py
│   │   ├── test_ai_collection.py
│   │   ├── test_ai_ml_rca.py
│   │   ├── test_app.py
│   │   ├── test_ci_callback.py
│   │   ├── test_ci_durable.py
│   │   ├── test_gemini_rca.py
│   │   └── test_rca_reliability.py
│   └── tools/
│       ├── audit_ai.py
│       ├── ci_callback.py
│       ├── register_ci_execution.py
│       ├── validate_live_rca.py
│       └── verify_ai.py
└── frontend-app/
    ├── package.json
    ├── package-lock.json
    ├── index.html
    ├── vite.config.ts
    ├── tsconfig.json
    ├── vitest.config.ts
    ├── public/
    └── src/
        ├── App.tsx
        ├── main.tsx
        ├── components/
        ├── features/
        ├── hooks/
        ├── styles/
        └── api.js / aiContract.js / repositoryData.js
```

Generated model files, local environment files, validation reports, virtual environments, and untracked frontend artifacts are not prerequisites supplied by this source tree.

## Final-Year Project Context and Technical Contributions

Cloud-ByteXL is structured as a final-year engineering project that connects web development, DevOps automation, relational data modeling, and applied AI. Its technical contributions center on integrating these concerns with explicit evidence, data provenance, and failure handling.

| Contribution | Implementation evidence |
| --- | --- |
| Repository-aware DevOps analysis | Source/configuration inspection and REST endpoints in [the Flask backend](backend/app.py), consumed by the React repository dashboard. |
| Reproducible workflow data collection | [Collector](backend/ai_intelligence/collector.py) and [GitHub client](backend/ai_intelligence/github.py) preserve repository/run/attempt identity and historical SHA context. |
| Leakage-aware experimental prediction | [ML pipeline](backend/ai_intelligence/ml.py) compares baselines and models with chronological splits; [service safeguards](backend/ai_intelligence/service.py) restrict live inference to queued attempts. |
| Evidence-grounded failure explanation | [RCA](backend/ai_intelligence/rca.py) and [fact validation](backend/ai_intelligence/rca_facts.py) separate primary and secondary evidence and reject unsupported provider output. |
| Reliable status persistence | [Durable callbacks](backend/ci_callbacks.py) and [migration 005](backend/migrations/005_ci_callbacks.sql) implement explicit deployment association, transactional receipts, and duplicate/conflict handling. |
| Verification of failure behavior | [Callback regressions](backend/tests/test_ci_durable.py) exercise concurrent requests, rollback, commit-time failures, populated-database upgrades, and actual process restarts. |

For project evaluation or a technical interview, a reproducible demonstration can connect a repository, explain a saved failure-log fixture, inspect an experimental model's evaluation limits, and show that one authenticated callback receipt survives Flask restart and replay. These demonstrations do not require a public server or a live paid AI request. The documented 174-test checkpoint provides reproducible implementation evidence alongside the measured limitations above.

## Limitations and Future Work

- **ML generalization:** collect more independent, naturally occurring workflow outcomes and evaluate genuine future queued predictions before making accuracy or calibration claims.
- **RCA validation:** expand independent datasets, human review, and cross-job causal analysis. A citation match alone does not establish that every claim follows from the evidence.
- **Frontend acceptance:** the local Figma replacement passed responsive checks at 1440/1024/768/390px on November 25. Source previews also passed after quota recovery; see [browser acceptance](frontend-app/BROWSER_ACCEPTANCE.md).
- **Fresh installation:** use the explicit, checksummed schema-only bootstrap for a new empty database. Existing AI/CI migrations remain additive; existing private databases must not be bootstrapped or copied to hosting.
- **Callback operations:** separately evaluate remote HTTPS delivery, identity/secret lifecycle, and automatic trusted run registration. No tunnel or public endpoint is enabled by the current workflow.
- **Service hardening:** the current local-admin identity model, legacy endpoints, development server, and repository heuristics are not a production multi-tenant security boundary.
- **Further monitoring:** broaden operational metrics and AI evaluation without conflating static repository evidence, historical backtests, and real deployed runtime observations.

## Conclusion

Cloud-ByteXL demonstrates how source inspection, historical workflow data, machine learning, evidence-grounded diagnosis, and transactional status handling can work together in a DevOps tool. Its strongest verified foundation is the backend: explicit data provenance, reproducible regression tests, isolated database checks, and durable callback behavior. Further frontend integration and broader real-world evaluation will determine how effectively that foundation supports day-to-day development.

For deeper implementation details, read [AI Intelligence](backend/AI_INTELLIGENCE.md), [Durable CI Callbacks](backend/DURABLE_CI_CALLBACKS.md), and [CI Verification](backend/CI_VERIFICATION.md). The broader [System Architecture document](System_Architecture.md) records design intent; its cloud-service diagrams should not be read as proof of deployed infrastructure.

## Independent RCA manual review (2026-11-21)

Review-package links below point to local generated files, which are not checked
into Git. A clean checkout contains the frozen regression fixtures; generating
the actual package requires the preserved original input artifacts.

Start with the plain-English [review guide](backend/reports/independent_review/REVIEW_GUIDE.md).
It explains all four failures and compares the earlier and improved responses.
Agent suggestions are separate in `suggested_decisions.json`; actual decisions
and rubric answers remain null in the worksheet until a person reviews them.

The user-requested [ChatGPT-assisted recommendations](backend/reports/independent_review/assisted_recommendations.json)
are stored separately from the human worksheet. They reject both #13 responses,
reject earlier/accept improved #21, and leave earlier #23/#27 uncertain while
accepting the improved responses for the observed HTTP 404 only. Run #13's
compiler outcome and the exact server-side reasons for HTTP 404 remain unresolved.
These are not independent human verification and were not submitted to any API.

[Provisional assisted metrics](backend/reports/independent_review/provisional_assisted_metrics.json)
contain decision statistics only: 3 accept, 3 reject and 2 uncertain across
8 reports on 4 workflows. The rejection proportion is 3/6 among resolved
recommendations; the 2 uncertain decisions are excluded. Earlier session: 2
reject, 2 uncertain; improved session: 3 accept, 1 reject. These proportions
are not correctness or production accuracy scores. Criterion-level accuracy
metrics are not inferred from acceptance decisions.

Reproduce these two assisted artifacts with
`python -m backend.tools.assisted_rca_recommendations`. This command preserves the
human worksheet and all original responses and evidence. Validation including
`backend/tests/test_assisted_rca_recommendations.py` plus the four review/RCA test
files listed below passed **68 tests**, with external HTTP blocked by test fixtures.

The [review package](backend/reports/independent_review/REVIEW_PACKAGE.md) presents
preserved log excerpts, independent agent proposals, and eight saved Gemini
responses across runs #13, #21, #23 and #27. These are proposals for manual review,
not completed human validation. Historical artifacts also identify failed runs
#4 and #8 with unavailable logs. Database and GitHub connectivity were unavailable
during initial evidence preparation, so these are historical availability counts.

Fill in [human_worksheet.json](backend/reports/independent_review/human_worksheet.json)
only after reviewing each response. Unresolved judgments stay null. The offline
calculator in `backend/ai_intelligence/review_metrics.py` provides primary-cause,
category, failed-step, evidence, unsupported-claim, fix and rejection rates, each with its own
resolved sample size. No human reviews are prefilled; initial metric denominators
are zero and rates are null. Four runs from one repository cannot establish
production accuracy.

Metrics include separate earlier/improved source sessions and distinct workflow
counts. Only rows explicitly marked human and completed contribute. Unanswered
criteria stay null and are excluded per criterion; uncertain decisions are
counted separately and excluded from the accept/reject rejection denominator.
This supports incomplete evidence without guessing a pass or failure.

Rebuild the package with `python -m backend.tools.prepare_independent_review`.
The builder reads saved artifacts, preserves any existing manual worksheet, and
makes no network, provider, database or verification API calls. To calculate
metrics from the completed worksheet, use the command in the package. The
existing verification API lacks primary-cause and uncertain-decision fields;
do not submit uncertain rows through it. No real report was submitted for human verification.

Validation: `backend/venv/Scripts/python.exe -m pytest
backend/tests/test_review_metrics.py backend/tests/test_independent_review_package.py
backend/tests/test_rca_reliability.py backend/tests/test_gemini_rca.py -q` passed 66 tests. The root `.venv` lacks
`jsonschema` for the existing RCA tests; the backend environment has it.

Generated `backend/reports/` and `backend/ai_audit.json` are ignored and are not
part of the proposed evaluation commit. Offline package tests use the explicitly
frozen historical fixture `backend/tests/fixtures/independent_review_inputs.json`,
so they do not require local generated reports. Regenerating the actual review
package still requires the original saved source files; a clean checkout only
contains regression inputs, not a new human evaluation. Source hash checks
confirm the two original RCA session files are unchanged. The human worksheet
has zero completed rows; no real report was submitted to the verification API.
Initial read-only access to the application database failed; the later isolated
test database is separate and does not verify its current state. Generated data
is excluded from the source commits. The reviewed RCA, ML reliability and
prospective verification changes are committed separately.

## ML historical audit and prospective plan (2026-11-21)

See [ML prediction audit](docs/ML_PREDICTION_AUDIT.md) for architecture, provenance,
leakage findings, the RCA commit scope and the prospective shadow implementation
plan. The saved historical dataset has **27 eligible runs: 21 success, 6 failure**,
split into **16 training / 5 validation / 6 test**. Recovered split class counts
are 13/3, 4/1 and 4/2 success/failure. These are historical records, not a fresh
database inventory; read-only database access was unavailable.

Reproduce the saved selected-model test scores and the DummyClassifier prior
baseline using `backend/venv/Scripts/python.exe -m backend.tools.replay_historical_ml`.
This replays saved probabilities and recovers the dummy training prior from
aggregate counts. It does not retrain or reconstruct missing training records.
The local saved logistic artifact also reproduced all six saved probabilities
when inspected read-only during the audit.

| Historical test metric (6 runs) | Selected logistic | Dummy prior |
| --- | ---: | ---: |
| Accuracy | 0.5 | 0.6666666667 |
| Precision / recall / F1 | 0 / 0 / 0 | 0 / 0 / 0 |
| PR-AUC (average precision) | 0.3333333333 | 0.3333333333 |
| Confusion matrix [[TN, FP], [FN, TP]] | [[3, 1], [2, 0]] | [[4, 0], [2, 0]] |

Both actual test failures were missed. The tiny validation sample contains only
one failure; its perfect validation F1 did not generalize. For #27, commit-size
features have large negative logistic contributions, explaining the extreme
low score without explaining the real HTTP failure. Runtime endpoint health is
not directly represented. No threshold was forced and no model was changed.

Feature tests verify exclusion of target outcome, duration, logs and errors,
and completion-time restrictions on history. The split helper now purges training
against the earliest surviving validation/test cutoff even when validation is
empty. The unchanged regression assertion now passes, with an additional exact
cutoff boundary test. Training still refuses insufficient partitions; the recorded
experiment had five validation rows. Historical feature availability and exact split
membership cannot be fully verified without the raw records.

Queued-run prediction, duplicate-resistant persistence, separate outcome joins
and timing validation already exist. Genuine prospective performance remains
unverified. Queued-state rechecks still race with run start; later reconciliation
must exclude at/after-start predictions and leave missing start evidence
unverifiable. No historical backtest is prospective evidence.

Follow-up [isolated shadow verification](docs/SHADOW_VERIFICATION.md): full backend
regression **212 passed, 0 failed, 0 skipped, 0 expected failures**, using a fresh
PostgreSQL 17 cluster on 127.0.0.1:55439 with database cloud_bytexl_ci_test and
role cloud_bytexl_ci. No personal or production database was contacted. ML regression:
**32 passed**; existing RCA regression: **68 passed**. All tests blocked unmocked
external HTTP; controlled lifecycle tests are not prospective accuracy evidence.
Focused PostgreSQL/shadow/callback suite: **60 passed, 0 failed, 0 skipped**.

The prediction service now rejects inconsistent identities and missing SHAs.
Persistence rejects stale completed-to-queued updates, mismatched commit metadata
and model/repository associations. Prediction insertion locks the eligible queued
run row through insertion; concurrent duplicates preserve one original prediction,
and outcome reconciliation preserves its original fields. Database rollback and
late/unverifiable timing exclusions are covered. There are no schema/migration,
provider, callback or frontend changes and no retraining/replacement of the saved
model. Generated reports and model artifacts remain excluded from commits.

A read-only GitHub check found 35 runs and no queued run. No workflow or failure
was manufactured. Genuine prospective prediction performance therefore remains
unverified; the next step is observing a naturally occurring eligible run and
its outcome. Historical accuracy and small-sample limitations remain unchanged.

## Live prediction readiness and proposed commit scopes

The [prospective prediction plan](docs/PROSPECTIVE_PREDICTION_PLAN.md) documents
the reviewed RCA/ML commit scopes and a step-by-step natural-run procedure with
independent read-only database readback. The reviewed scopes are recorded in
three focused source commits; publication and merge are separate actions.
Generated reports, secrets, model artifacts and unrelated frontend/root-package
changes are excluded from these commits and preserved locally.

The running Flask API creates the prediction service but does not automatically
watch GitHub. POST `/api/ai/v1/predictions` enqueues a task and submits it to the
API's executor. The signed `/api/ai/v1/webhook` handles `workflow_run` requested
and completed actions; it also accepts a queued action that GitHub does not
document for that event. GitHub's `in_progress` action is ignored, and requested
is not emitted for reruns. A separately started CLI worker polls **database
tasks**, not GitHub runs. There is no built-in periodic GitHub observer or CLI
predict command. See [GitHub workflow events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_run).

A secret-safe check of local file/shell configuration found the GitHub token
present but webhook secret, repository allowlist and admin token absent. This
does not authenticate an already running process's environment or prove token
permissions. Webhook delivery and worker uptime are not established. Local
loopback administration can operate without an admin token; remote operation
requires deliberate authorization/allowlist setup. No settings were changed.

Before a genuine session, authenticate the existing model metadata/artifact,
prepare an approved dedicated observation database, run the API/recovery worker,
and approve either real webhook delivery or a bounded observer calling the
existing API. Preserve queued observation times, exact run/attempt/SHA, immutable
prediction fields and independent pre-start readback, then reconcile the actual
outcome. `predicted_at` is sampled before insertion; the existing matched flag
alone cannot prove pre-start database commit. The plan excludes cases lacking
independent timing evidence, even if that flag is matched.

Full backend rerun with isolated PostgreSQL: **212 passed, 0 failed, 0 skipped,
0 expected failures** (30 existing joblib/NumPy deprecation warnings). This covers
controlled persistence/concurrency, RCA and durable callbacks; no new live
observation was performed. Prospective prediction count for this task remains
**zero**, prospective metrics remain null, and historical accuracy is unchanged.

## Local observation assessment (2026-11-22)

The [local polling assessment](docs/LOCAL_OBSERVATION_ASSESSMENT.md) recommends
an opt-in, authenticated local runner reusing `IntelligenceService.predict`
directly with dedicated PostgreSQL writer/reader connections. That assessment
was the design stage; an opt-in implementation is now documented below. No public
endpoint, external webhook delivery, workflow changes or hosting are required.
The implemented runner adds rate-aware discovery, rerun-safe attempt tracking, an append-only
evidence ledger and independent readback for pre-start persistence. Existing
`matched` status alone is insufficient for the stronger timing claim.

No live Actions observations or prediction submissions were started during this
assessment. The implementation is locally tested; a bounded real observation session still needs
explicit approval. Historical backtests, controlled tests, assisted RCA review
and genuine prospective results remain separate; no new accuracy is claimed.

Targeted assessment regressions: **53 passed, 0 failed, 0 skipped, 0 expected
failures**. The run-state test now supplies a valid identity so it checks the
eligibility gate rather than an earlier missing-SHA guard. This is separate from
the prior 212-pass main-branch PostgreSQL/Docker checkpoint; no full integration
rerun or new prospective observation is claimed here.

## Local Actions observer (offline verification only)

The [local observer guide](docs/LOCAL_OBSERVER.md) documents
`python -m backend.tools.observe_actions`, a bounded outbound-GET runner that
reuses `IntelligenceService.predict` and existing PostgreSQL persistence. No
Flask listener, hosting, paid provider or external webhook is required. No live
session has been started, and the saved model is not retrained or replaced.

Configuration requires an explicit repository allowlist, authenticated GitHub
Actions/Contents read access, pinned original model UUID/SHA-256, and separate
writer/reader roles in a dedicated loopback `cloud_bytexl_observation_*` database.
The CLI reads `GITHUB_TOKEN`, `OBSERVER_WRITER_DSN` and `OBSERVER_READER_DSN` from
the environment without loading .env or falling back to development DB settings.
`--dry-run` is configuration-only: no sockets, database queries or ledger writes.
Only a separately approved `--run` invocation starts observation; Ctrl+C requests
graceful shutdown. Safe placeholder examples and minimal SQL grants are in the guide.

Defaults are 15-second polls, a 900-second session, 300 total reserved HTTP
requests and 60 polls. The budget includes service snapshots/rechecks, pagination
and retries, not just discovery. Rate headers/backoff, conditional discovery,
timeouts, cancellation and response bounds prevent busy/unbounded polling.
Reruns use exact run IDs/attempts without a creation-time-only discovery filter.
The existing model cutoff can still conservatively skip very old reruns.

A locked, fsynced, hash-chained JSONL ledger preserves request/state, prediction,
independent readback and outcome evidence across restarts. Only independently
read committed predictions that precede all actual attempt job starts with
declared, validated clock-error/precision margins can receive `eligible_prestart`.
Unknown clock error, late readback, missing timing or identity/provenance changes
stay excluded/unverifiable even if the existing store reports matched. No
database commit time is invented; no accuracy score is automatically generated.
No schema migration or alternative prediction table/model was added.

Offline verification on the dedicated development branch: **278 passed, 0 failed,
0 skipped, 0 expected failures**, using disposable PostgreSQL 17 and mocked
GitHub responses. This includes 61 observer tests and all existing backend/RCA/
callback regressions. There were 68 existing joblib/NumPy deprecation warnings.
The dry-run was also exercised with placeholder credentials and made no network
or database connections. Original RCA/model artifacts and frontend/root-package
work remain unchanged. This is controlled verification, not a real observation
or improved ML accuracy claim. A separately approved live session is still required.

## Delivery integration checkpoint (November 22, 2026)

This historical checkpoint records the pre-publication state. Its references to
uncommitted changes and blocked checks describe that stage, not the current PR.
The security gate above records the subsequently published and verified fix.

The current working tree adds persisted Actions history, explicit historical/shadow
labels, blank manual-review choices, visible database-save warnings, request
cancellation/timeouts and source previews pinned to the analyzed commit. Model
training, live predictions and configured-provider calls are disabled by default
in the UI; the public configuration example is `frontend-app/.env.example`.
These interface flags do not replace backend authorization.

Local verification: **285 backend tests passed, 0 failed, 0 skipped, 0 expected
failures**, with isolated PostgreSQL 17; **12 frontend contracts passed**, and
frontend lint/build passed. The backend emitted 68 dependency deprecation warnings;
Vite warned about the approximately 672 kB JavaScript chunk. Current Docker smoke
verification is blocked by an unavailable daemon, and the browser tool could not
reach the local Vite server, so fresh visual/end-to-end acceptance remains pending.

The [delivery audit](docs/DELIVERY_AUDIT.md) contains the integration matrix,
Figma-reference mapping, exact remaining blockers, setup/demo procedure and
November 23–25 checklist. All 61 original frontend/root files were backed up and
their backup hashes verified before the five intentional existing-file edits.
Original RCA evidence, unanswered human worksheet, assisted recommendations,
credentials and saved models retain their preservation hashes. No live session,
independent human review, retraining or improved accuracy is claimed. Genuine
prospective prediction count remains **zero**. Changes are uncommitted/unpublished.

### Authentic demo data and manual acceptance

The [final demo acceptance guide](docs/FINAL_DEMO_ACCEPTANCE.md) provides exact
Windows startup commands, screenshot-by-screenshot browser checks and a proposed
approval-gated historical-data copy. Read-only diagnostics recovered access to the
original local database outside sandbox networking: 28 runs, 12 historical
backtest predictions, 28 outcomes, two original models and 21 unverified RCA
reports are available; no human reviews exist there. Both models pass artifact
integrity loading; only one has the current feature-version metadata. Original
migration receipts 001–004 match; migration 005 has not been applied there, and
no upgrade was performed.

That pre-copy assessment found an empty isolated database. The subsequently
approved [authentic demo copy](docs/AUTHENTIC_DEMO.md) is now populated in
`cloud_bytexl_demo_20261123` on loopback port 55439, with a separate SELECT-only
application role. Independent readback matches all nine source table hashes:
27 unique runs / 28 attempts, 12 historical backtests, 28 outcomes, two models
and 21 unverified RCA reports. Source data and migration receipts remain unchanged;
official migrations 001–005 ran only on the demo. No metadata was invented and
no live prediction was requested. All 78 primary report citation references resolve
to original report evidence; this does not establish semantic correctness.

Seven historical API endpoints returned SUCCESS; mutation-denial checks passed.
The protected local demo launcher validates its destination and blocks live AI
actions. Exact Windows commands and its local-only configuration requirements
are in the demo guide. Subsequent user-reported desktop AI, mobile 400px and
tablet 768px checks passed; the full demo rehearsal and broader error/console
checks remain on the checklist. API success alone does not establish browser
or end-to-end acceptance. Prospective predictions and independent human
reviews remain zero; the preserved-evidence fallback remains available.

The [November 23 submission readiness checkpoint](docs/SUBMISSION_READINESS.md)
records a fresh **12/12 frontend test pass**, successful lint/build and seven
successful historical API checks. The Vite-served modules use the real loopback
API; browser-side Network activity and rendered screens still require manual
acceptance after the prior automation safety stop. Desktop/tablet/mobile results
were explicitly unverified at that checkpoint. Subsequent user-reported manual
inspection is recorded in the final release review. The guide includes screenshot expectations, the final
demo sequence and the November 25–26 checklist. No new application source changes
or backend regression rerun were needed for this documentation/checkpoint task.

## Final release review (November 23, 2026)

This is the historical pre-publication review; its proposed-commit and CI-status
wording is preserved as a checkpoint. Current security publication and CI status
are recorded in the frontend dependency security gate above.

Fresh isolated regression results: **285 backend passed, 0 failed, 0 skipped,
0 expected failures**, including **61 observer tests**; **12 frontend tests
passed**, lint/build passed. There are 68 joblib/NumPy deprecation warnings and
the existing approximately 672 kB Vite bundle warning. Original/demo data hashes
and saved model/evidence hashes remain unchanged; demo access remains SELECT-only.
The security review found no actual credential exposure in proposed files; one
credential-URL match is an intentional public redaction-test placeholder.

[FINAL_RELEASE_REVIEW.md](docs/FINAL_RELEASE_REVIEW.md) lists the exact proposed
commits, excluded private/generated assets, user-reported manual acceptance,
safe shutdown/startup dependencies and outage fallback. Provisioning credentials,
database/export files and local demo utilities stay ignored, not in the release.
The local Docker daemon remains unavailable; existing GitHub Docker evidence is
historical until a new run completes. The three reviewed commits are created;
branch publication and PR creation are approved. No merge, deployment, live
observation or paid provider call is authorized by that publication approval.
Prospective predictions and independent human reviews remain zero.

## Post-merge AI verification (November 23, 2026)

[Final live observation preflight](docs/FINAL_LIVE_OBSERVATION_PREFLIGHT.md)
records the read-only refresh preview, pinned-model and separate-role checks,
configuration-only dry-run and exact bounded session profile. The result is
**NO-GO**: a whole-session clock-error bound, token restriction confirmation
and separate live-session approval remain outstanding. The subsequently approved
historical refresh is complete: 44 attempts / 43 unique runs, 44 outcomes,
21 jobs and 308 steps in the dedicated observation database; zero predictions.
No live observation was performed. See the preflight's latest follow-up below.

Subsequent authorized Windows UAC recovery on November 23 succeeded: the last
successful synchronization advanced to 19:44:55 IST and the stale-data error
cleared. This does not establish a 900-second clock uncertainty bound; timing
qualification remains NO-GO. GitHub account authentication was verified, while
the loaded credential's Byte-XL display-name identity and effective restrictions
remain unverified. No live observer session has started.

[AI_VERIFICATION_20261123.md](docs/AI_VERIFICATION_20261123.md) records actual
one-shot GitHub read authentication, a separate prepared observation DB with
least-privilege writer/reader roles, pinned-model integrity, independent readback,
controlled ledger restart and configuration-only dry-run. That historical report
predates the completed seed refresh and successful Windows synchronization
recovery described above. A justified clock-error bound, credential confirmation
and exact live-session approval remain outstanding; the read-only demo is never
used for observation writes.

Existing ML training was reproduced on authentic data without source/demo writes
or replacing the pinned model: 16 train / 5 validation / 6 previously examined
test runs. Logistic historical accuracy remains 50%; failure recall is zero for
Logistic, Random Forest and Dummy. Validation-only threshold exploration still
selects 0.5; no independent new test set or supported accuracy improvement exists.

[RCA reviewer instructions](docs/RCA_REVIEWER_INSTRUCTIONS.md) accompany a
separate recommendation-free evidence packet and blank worksheet. Original eight
response IDs/evidence and the original human worksheet remain unchanged. Completed
human reviews remain zero and human correctness rates remain null. Full isolated
backend regressions pass: **285 passed, 0 failed/skipped/expected failures**,
including 61 observer tests. No frontend redesign, provider call, commit or push
is part of this verification task.

## Final submission rehearsal (November 23, 2026)

[Submission demo package](docs/SUBMISSION_DEMO_PACKAGE.md) contains exact local
launch commands, a seven-minute walkthrough, speaking outline, authentic outage
fallback and technical Q&A. Fresh browser checks verified public repository
analysis, saved AI history/RCA, inline evidence, mobile navigation and responsive
views at 1440/768/400 pixels. The expected SELECT-only repository catalog-save
warning remains visible. Seven demo GET endpoints passed and all nine authentic
demo table hashes matched the import receipt. Citation evidence is inline;
separate citation jump-links are not implemented.

This rehearsal ran **109 relevant offline backend tests (1 PostgreSQL opt-in
test skipped), 12 frontend tests, frontend lint and production build**. The build
has a nonblocking bundle-size warning. The earlier 285-test full-suite checkpoint
above remains separate historical evidence. No application source, frontend,
Figma assets, model or database records were changed in this rehearsal.

[Independent reviewer handoff](docs/INDEPENDENT_REVIEW_HANDOFF.md) supplies no
suggested decisions and points to the separate packet and blank templates. Zero
completed independent reviews and zero verified prospective predictions remain.
The prospective timing gate is NO-GO; Byte-XL credential identity still requires
operator confirmation. Neither blocks the authentic historical demonstration.

## Vercel + Render preparation (November 24, 2026)

[Deployment guide](docs/VERCEL_RENDER_DEPLOYMENT.md) specifies Vercel with project
root `frontend-app`, Render native Python/Gunicorn and a new managed PostgreSQL
database. `render.yaml`, `gunicorn.conf.py` and `frontend-app/vercel.json` prepare
hosting without activating resources. Production starts with
`gunicorn --config gunicorn.conf.py backend.wsgi:app`, never the Flask development
server. No AWS deployment, Compose or Nginx setup is needed.

The hosted entry point requires `PUBLIC_DEMO_MODE=1`, explicit HTTPS CORS origins,
an allowlisted repository, TLS PostgreSQL and disabled providers/debug/callbacks.
It exposes only status, approved stored AI-history reads and read-only GitHub
repository/file analysis. Training, predictions, RCA generation, human-review
submissions, webhooks, callbacks and other routes are denied. Repository analysis
skips database persistence and explains this with a read-only warning. Runtime
uses a dedicated SELECT-only database role; `/readyz` validates its readiness.
Local development behavior remains separate.

A fresh managed database has no historical demo data, model metadata or trained
model binaries. A separate approved, sanitized export with provenance is required
before publishing authentic history. Original/demo/observation databases, evidence,
saved model artifacts and the finalized submission ZIP remain unchanged. No cloud
resources or live observers have been started. Historical ML accuracy remains
50% on six test runs with 0% failure recall; verified prospective predictions and
independent human RCA reviews remain zero.

Production frontend builds now require `VITE_API_BASE_URL` to be an explicit HTTPS
backend origin, with no `/api` suffix or localhost fallback. Set all three
`VITE_ENABLE_*` flags false. `VITE_*` values are public, never secrets. CI supplies
an inert HTTPS build fixture and includes a Linux Gunicorn smoke check; GitHub execution
for this deployment revision is checked separately after publication. The guide includes costs/free-tier
limits, account approvals, clean bootstrap commands, data publication controls,
deployment verification and rollback. No deployment is authorized yet.

## Local Figma frontend replacement (November 24, 2026)

The isolated `feature/figma-frontend-replacement` worktree uses the supplied Figma
design in the existing `frontend-app` application. It has one TypeScript entry
point and reusable shell, data hooks, cards/tables and feature pages for Mission
Control, Repository, Analysis, Issues, Security, Recommendations, Architecture,
CI/CD, Docker, Kubernetes, Reports and AI Intelligence. See
[frontend migration notes](frontend-app/MIGRATION.md) for file scope, verification,
manual acceptance and the recoverable pre-migration snapshot.

Repository analysis and SHA-pinned file previews use the unchanged Flask contracts.
Local catalog saves and hosted read-only warnings remain distinct. Full scan
history is session-only; restoring a catalog does not restore an analysis. Stored
workflow attempts, historical metrics/backtests, model identities, original RCA
claims/uncertainty and inline evidence are displayed without fabricated telemetry.
Citation buttons now focus the matching quoted evidence; unresolved IDs stay
unresolved. Security and infrastructure screens describe source rules, not
complete vulnerability scanning, Docker operations or a Kubernetes connection.
Reports provide actual-data JSON export and browser print/save PDF.

React, React DOM and Vite retain their reviewed versions. Tailwind was deliberately
migrated from 3 to 4 with its Vite plugin; old PostCSS configuration and obsolete
UI/styles were removed after automated checks, with a recoverable local snapshot.
TypeScript checking is part of `npm run build`. `npm test` runs Node contracts and
Vitest/React component tests; `npm run lint` includes TSX. Use the existing Node 22
setup, `npm ci --prefix frontend-app` and the same Vite development command above.
For hosting, configure an explicit HTTPS `VITE_API_BASE_URL`. Hosting safeguards,
Vercel SPA routing and fresh database bootstrap are included in the separate deployment commit.

Production omits local administration, sync, training, prediction, new RCA and
human-review submission controls. All three VITE_ENABLE_* settings remain false.
No provider, monitoring or retraining was started. Historical model limitations,
zero established independent human reviews and zero verified prospective results
remain unchanged. No data/model/backend implementation change accompanies the UI.

On November 25, Playwright with installed sandboxed Chrome verified the actual
production build against local Flask and authentic read-only PostgreSQL history.
All 12 destinations passed at 1440/1024/768/390px, with no observed page overflow,
card overlap or JavaScript page errors. JSON download, print, historical AI data,
RCA citations and hosted read-only controls were exercised. Source previews
returned genuine HTTP 200 at 1440/1024px initially and at 768/390px after the
unauthenticated GitHub quota reset. **Local frontend acceptance is PASS**; no
credential substitution was used. The local production test forwards an inert
HTTPS API origin to loopback Flask; deployed TLS/CORS is not verified by this.

Browser testing fixed case-insensitive GitHub repository identity comparison,
report-button overlap, and report/print readability. **24 Node contract tests and
23 React component tests passed (47 total)**; TypeScript, lint and production
build passed. Full and production npm audits were rerun with zero findings. The prior 12
backend/API regressions remain an earlier checkpoint; no backend or dependency
changes accompanied these browser fixes. See [browser evidence and limitations](frontend-app/BROWSER_ACCEPTANCE.md).
Browser verification did not deploy the application or alter the frozen submission package.

### Frontend-only publication boundary

The frontend-only commit passed 21 contract and 23 component tests (44 total).
The following deployment commit adds the separately reviewed hosting safeguards,
production API-origin checks, Vercel routing and fresh PostgreSQL bootstrap. The
combined suite has 24 contract and 23 component tests (47 total). Historical browser
acceptance remains valid; cloud creation and public deployment still require approval.

## Hosted background AI (free-tier best-effort)

The Render WSGI entry point optionally starts a bounded background thread when
`HOSTED_AI_ENABLED=1`. It authenticates to Neon with a separate
`AI_WORKER_DATABASE_URL` belonging to the `cloud_bytexl_ai_worker` role.
The visitor-facing `DATABASE_URL` **must remain** the dedicated
`cloud_bytexl_public_demo` SELECT-only role. Never expose either connection
URL in Vercel, source control, screenshots or logs.

The background worker requests at most 40 recent GitHub Actions runs per
poll, syncs stored attempts and available evidence, trains the existing
**experimental** model on chronologically eligible historical data, produces
historical backtests and grounded **rules-based** RCA for failures, and makes
best-effort queued-run shadow predictions only while a queued run is still
eligible. The browser automatically reloads read-only AI results every minute.
Nothing gives visitors permission to run a training job or write to Neon.

Required Render settings: `HOSTED_AI_ENABLED=1`,
`AI_WORKER_DATABASE_URL=<direct TLS URL for the restricted AI worker role>`,
`PUBLIC_DEMO_MODE=1`, `RCA_PROVIDER=none`,
`CI_CALLBACK_ENABLED=0` and an authorized read-only `GITHUB_TOKEN`.
Do not substitute the database owner or public reader for the worker connection.
Keep one Gunicorn worker as configured. This feature uses no paid LLM API.

**Limitations:** Render Free sleeps during inactivity, so its daemon thread is
not a durable scheduler; it can miss short-lived queued CI runs. Historical
backtesting must never be described as verified prospective accuracy.
Model artifact files live on Render's ephemeral disk and must be retrained
after a restart; earlier version rows remain in Neon. Rule-based RCA is
identified as evidence rules, not falsely labeled Gemini-generated.
The worker intentionally does not offer unrestricted live training, automatic
fixes, deployment mutations, paid provider calls, or model generalization
guarantees. For reliable always-on observation, use an appropriately
scheduled and tested architecture rather than claiming the Free instance is
continuous. This section describes hosted experimental intelligence only.

### Accuracy evidence, model selection, and honest holdout reporting

The AI dashboard renders the actual chronological holdout and **all fitted candidate
comparisons** rather than presenting the best accuracy without context. If the
test interval contains no failed runs, failure recall/F1 and discrimination
are displayed as **Not measurable**, even if the stored sklearn value is 0;
an all-success interval is not proof of accurate failure detection.
The selected model is based on validation F1 and validation Brier score,
never on the final test set. A majority-class dummy baseline may legitimately
win when validation has insufficient failed runs. Training uses only the
target repository's traceable, pre-outcome GitHub Actions history: importing
unrelated public datasets or duplicating failure cases to raise an accuracy
number would be misleading and is not done.

The hosted worker now reads at most 100 recent runs per bounded GitHub API
request and retrains only on a model restart or after at least 12 additional
eligible completed first attempts. Existing historical model versions and
their metrics remain intact; no results are overwritten or fabricated.
The independent, prospective queued-run prediction path remains best-effort
and is not advertised as reliable with Render Free sleeping.

### Chronological rolling-origin evaluation (experimental)

Beyond the original untouched 60/20/20 chronological holdout, a **retrospective
walk-forward replay** evaluates a separate fixed logistic regression baseline
on successive historical runs. Before each target run's creation timestamp,
it fits using only earlier runs whose outcomes already completed; it excludes
same-commit runs and duplicate commits, and requires at least ten prior
independent examples with at least two failures and two successes.

The replay includes a historical failure-rate comparator under the same
evaluation protocol, fixed threshold 0.5, observed evaluation class counts,
skipped-run reasons, and an audit trail of prior-training cutoff timestamps.
Its results are displayed separately from the selected model's held-out
evaluation. **Never use the replay scores to choose the deployed model or
claim a verified, prospective live prediction.** If replayed targets
contain only one outcome class, the dashboard explicitly declares failure
recall, F1 and ROC-AUC *not measurable*. These limitations cannot be solved
by injecting synthetic failure labels into the reported results.

The hosted background worker recomputes the new audit once for existing
model versions that lack it by fitting and saving a distinct new version;
the original version and its metrics remain intact. Render Free may sleep,
so no continuous observer service-level guarantee is made.

Hosted worker startup optimization: on instance startup, a missing walk-forward audit is calculated from already stored, labeled Neon history **before** collecting additional remote GitHub Actions logs. This reduces dependence on a long external sync during a Render Free wake period. The audit is still retrospective; it does not supply a prospective accuracy guarantee.

### Evidence-gated experimental shadow predictions

Model training is distinct from authorization to emit live risk scores.
Every newly trained model stores an explicit `release_gate` assessment.
The public AI Intelligence screen displays the model's release decision and
precise supporting reasons.

The conservative `shadow-release-v1` policy requires at least three
failed and ten successful runs in the untouched chronological holdout;
failure recall >= 70% and failure precision >= 50% on that holdout;
at least five failed and twenty successful replay targets; and >= 70%
recall, >= 50% precision, plus lower Brier error than the historical
failure-rate baseline in a walk-forward replay **of the same model
family**. The current rolling replay covers the logistic baseline only;
another selected model cannot borrow its evaluation.

If criteria are not met, the hosted observer records an
`insufficient_data` event with the actual reasons and does not emit
an unsupported shadow probability. Passing would permit **no-impact
experimental shadow scoring only**, never autonomous repair or a claim
of proven prospective accuracy. These thresholds are a conservative
project release policy, not established universal guarantees. New
training data and proper independent evaluation are needed before
reconsidering the model's suitability.

### Hosted repository scan responsiveness and AI evidence access

The hosted public workspace now bounds synchronous GitHub source inspection to at
most 48 priority-selected text files (five-second individual raw-file read
timeouts, twelve parallel readers). It can still return partial coverage;
inspected evidence is never fabricated. The browser scan has a 75-second
deadline with a visible Cancel action and Escape keyboard handling, and
always restores navigation on success or failure. A failed refresh preserves
the last successful repository assessment.

Public AI Intelligence is readable even if a new repository scan has not
completed, using the existing allowlisted Cloud-ByteXL repository's Neon
history. Its historical overview tolerates Render Free cold startup for up
to 60 seconds. Only past evidence, model evaluations, and grounded RCA are
available; prospective prediction accuracy remains unverified, and hosted
training/provider actions stay disabled. No paid resources are enabled.

### Public demo read-only storage notice

After a successful repository assessment the frontend renders a small, dismissible **informational** banner explaining that results are available in the current workspace but public visitors cannot save the repository record into PostgreSQL. This expected security restriction is no longer treated as a red error. Genuine repository scan failures still appear separately as errors. The deployment remains read-only; no database, authorization or hosting policy changes were made.

### Public website repository permission and functional mock audit

The **public read-only** hosted demo approves `saksham-1326/Cloud-Byte-XL-Project`
and `IshitaNainwal/devops-exercises`. Enter either GitHub URL or select it
in the Connect dialog. Vercel's `VITE_ALLOWED_REPOSITORIES` and Render's
`AI_ALLOWED_REPOSITORIES` accept comma-separated GitHub repository full names.
Keep the two lists synchronized and keep Cloud-ByteXL first in Render's list
so the existing hosted AI worker continues to observe its workflow history.
The public AI reader returns stored evidence scoped to the selected repository.

Offline regression checks include mocked successful and forbidden repository
requests, malformed URLs, network and invalid-response handling, all 12
navigation route contracts, scan cancellation/retry, mocked historical AI
metrics and RCA, and denial of public AI mutations. Flask route tests verify
the allowlist, case-insensitive canonical identity, and read-only permission
gate without touching live Neon or GitHub. These tests **do not** establish
full real-browser functionality or AI model accuracy; interactive production
acceptance and prospective model validation remain separate requirements.
