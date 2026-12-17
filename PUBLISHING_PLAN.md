# NeuroProxy — Public Release & Portfolio Publishing Plan

> **Target State:** Publishable, zero-dependency Go `net/http` middleware library (`github.com/Jotadebeese/neuroproxy/pkg/neuroproxy`, `v0.1.0` on `pkg.go.dev`) + live interactive workbench at `neuroproxy.jotadebeese.com` (Google Cloud Run) + flagship **Projects & Products** card & engineering case study on [`jotadebeese.com`](https://jotadebeese.com) (mirroring Forthweb).
> **Repository:** `c:\Users\juanb\Desktop\neuroproxy` (`github.com/Jotadebeese/neuroproxy`)
> **Created:** 2026-11-29

---

## 1. North Star Positioning & Engineering Thesis

Experience-hardened Staff/Senior engineers immediately push back on *"let an LLM silently rewrite live payment webhooks in production."* To pass senior code review and stand out as a real systems & AI-infrastructure project, NeuroProxy is positioned around four defensible principles:

1. **Shadow Mode by Default (`ModeShadow`):** On `400` / `422` / `409` schema rejections, NeuroProxy observes the drift asynchronously/out-of-band, synthesizes and verifies a deterministic adapter rule, and emits an incident hook / PR diff **without mutating live ledger traffic**. Active inline healing (`ModeHeal`) is an explicit opt-in for telemetry, ETL, or tolerant webhook pipelines.
2. **Cold-Path LLM → Hot-Path Deterministic Compiler:** The LLM runs once on a novel structural fingerprint. Verified mappings compile into an in-memory thread-safe LRU cache (plus an optional Redis `RuleStorage` adapter) that replays transformations in `<0.2ms` at `$0` LLM cost.
3. **Mathematical Value Conservation Guardrail:** Before any synthesized payload is accepted or re-dispatched, recursive scalar provenance verification proves every leaf value (numbers with explicit scale factors, strings, IDs, emails, booleans) traces back to the raw incoming payload—vetoing fabricated values (`422`).
4. **100% Credibility Rule:** Every claim in `README.md`, `pkg.go.dev` docstrings, and `jotadebeese.com` must match the shipped code 1:1:
   - Fix React version mismatch (`package.json` uses React 18, not React 19).
   - Align Gemini model references (`gemini-3.8-flash` consistently, configurable via `GEMINI_MODEL`).
   - Return real HTTP status codes (`400`, `422`, `200`) instead of wrapping every failure in `200 OK`.
   - Upgrade `guardrail` so provenance actually covers all scalar types instead of only `"cents"` / `"quantity"`.
   - Replace the stubbed `ExportGoMiddleware()` with real compilable Go middleware code (verified with `go/parser`).

---

## 2. Target Repository Layout & Cleanup

### Target Tree
```text
neuroproxy/
├── pkg/
│   └── neuroproxy/                 # Public zero-dependency Go library (pkg.go.dev)
│       ├── types.go                # Mode, ServiceContract, FieldMapping, GuardrailReport, Incident, LearnedRule
│       ├── engine.go               # Core lifecycle coordinator (Shadow / Heal / Bypass)
│       ├── middleware.go           # Standard net/http Middleware(cfg) + responseRecorder
│       ├── guardrail.go            # Schema-agnostic recursive scalar provenance verifier
│       ├── cache.go                # Thread-safe LRU RuleStorage + structural fingerprint + nested ApplyRule
│       ├── circuit_breaker.go      # Token bucket rate limiter + 3-state circuit breaker
│       ├── synthesizer.go          # Pluggable Synthesizer interface + FuncSynthesizer
│       ├── gemini.go               # Default GeminiSynthesizer (structured JSON output)
│       ├── export.go               # Real compilable Go net/http middleware code generator
│       ├── engine_test.go          # Concurrency & lifecycle tests
│       ├── middleware_test.go      # HTTP status preservation, ModeShadow/ModeHeal/ModeBypass, OnDrift
│       ├── guardrail_test.go       # Table-driven scalar provenance & hallucination veto tests
│       ├── bench_test.go           # Go benchmarks (Fingerprint, ApplyRule, Guardrail, Hot-Path Process)
│       └── redis/                  # Optional pluggable RESP Redis RuleStorage adapter
│           ├── redis.go            # Buffered bufio.Reader framing, io.ReadFull bulk strings, AUTH, deadlines
│           └── redis_test.go
├── internal/
│   ├── demo/                       # Isolated demo contracts, chaos presets, simulated upstreams & offline fallback
│   ├── forwarder/                  # Pooled HTTP transport with strict SSRF IP/CIDR DialContext guard
│   ├── gateway/                    # Workbench REST API, per-IP rate limiter, static SPA server
│   ├── config/                     # Runtime config (.env, PORT, GEMINI_API_KEY, REDIS_URL, STATIC_DIR)
│   └── telemetry/                  # Google Cloud Structured Logging & X-Cloud-Trace-Context correlation
├── cmd/
│   └── neuroproxy/
│       └── main.go                 # Single canonical binary entrypoint
├── frontend/                       # React 18 + TypeScript + Vite + Tailwind workbench (jotadebeese.com DNA)
├── .github/
│   └── workflows/
│       └── ci.yml                  # go vet, go test -race, go test -bench, go build, frontend npm ci && build
├── Dockerfile                      # Multi-stage <20MB container (copies pkg/, cmd/, internal/, frontend/out/)
├── cloudbuild.yaml                 # Cloud Build -> Artifact Registry -> Cloud Run (max-instances=2, Secret Manager)
├── LICENSE                         # MIT License
├── README.md                       # Honest engineering README with Go snippet, Shadow vs Heal, real benchmarks
└── PUBLISHING_PLAN.md              # This living plan
```

### Legacy & Hackathon Clutter to Remove
- [ ] Delete duplicate `internal/proxy/` package (superseded by `pkg/neuroproxy/`).
- [ ] Delete duplicate root `main.go` (keep `cmd/neuroproxy/main.go` as the sole entrypoint).
- [ ] Remove untracked / binary / pitch-deck clutter from repo root:
  - `test_neuroproxy.exe`
  - `NeuroProxy _ AI Builder Cup Pitch Deck.pptx`
  - `extracted_slide_assets/`
  - `scripts/` (`analyze_slides.py`, `build_minimalist_pitch_deck.py`)
  - `NEUROPROXY_TRANSFORMATION_REPORT.html`
  - `PITCH_DECK_OUTLINE.md`
  - Old hackathon `PLAN.md` (superseded by `PUBLISHING_PLAN.md`)
- [ ] Ensure `.gitignore` ignores `*.exe`, `*.pptx`, `.env`, `.env.local`, and `frontend/node_modules/`.

---

## 3. Phase 1 — Core Go Library (`pkg/neuroproxy`), Guardrail Hardening, SSRF Security & CI

### 1.1 Public Library API Design (`pkg/neuroproxy`)
- [ ] Define `Mode` enum (`ModeShadow` default, `ModeHeal`, `ModeBypass`).
- [ ] Define pluggable `Synthesizer` interface (`Synthesize(ctx context.Context, req SynthesisRequest) (*SynthesisResult, error)`) plus `FuncSynthesizer` helper for tests and custom LLM adapters.
- [ ] Implement `GeminiSynthesizer` in `pkg/neuroproxy/gemini.go` reading `GEMINI_MODEL` (defaulting cleanly to `gemini-3.8-flash`) with strict structured JSON decoding and zero hardcoded domain presets.
- [ ] Upgrade `RuleStorage` & `LRUCache` in `pkg/neuroproxy/cache.go`:
  - Support nested dot-notation target paths (`a.b.c`) in `ApplyRule` (not only flat top-level keys) so nested contracts work end-to-end.
  - Keep thread-safe `sync.Mutex` / `sync.RWMutex` semantics race-free under `go test -race`.
- [ ] Upgrade `pkg/neuroproxy/redis/redis.go`:
  - Replace single-dial 4KB fixed buffer read with `bufio.Reader` RESP line parsing + `io.ReadFull` for arbitrary-size bulk strings (prevents >4KB rule truncation).
  - Support optional `AUTH` credentials parsed from `redis://:password@host:port`, dial/read/write deadlines, and safe fallback.
- [ ] Build `Middleware(cfg MiddlewareConfig) func(http.Handler) http.Handler` in `pkg/neuroproxy/middleware.go`:
  - Buffers JSON request bodies up to configurable `MaxBodyBytes` (default `1MB`) and restores `r.Body` before passing downstream.
  - In `ModeHeal`, checks structural fingerprint against compiled `RuleStorage` on the hot path before calling `next`.
  - Captures downstream status and response via `responseRecorder`.
  - Triggers synthesis + Value Conservation guardrail only when downstream returns configured failure statuses (`400`, `422`, `409`).
  - Preserves real HTTP status codes (never converts upstream `400`/`422` failures into `200 OK`).
  - Fires `OnDrift(Incident)` callback hook in both `ModeShadow` and `ModeHeal` (async/non-blocking option for Shadow Mode).
- [ ] Replace stubbed `ExportGoMiddleware()` in `pkg/neuroproxy/export.go` with real, compilable Go `net/http` middleware code implementing the learned `FieldMapping` transforms (`extractPath`, `setNestedPath`, `coerce`), verified with `go/parser.ParseFile` in unit tests.

### 1.2 Schema-Agnostic Value Conservation Guardrail (`pkg/neuroproxy/guardrail.go`)
- [ ] Remove hardcoded `"cents"` and `"quantity"` checks.
- [ ] Implement recursive leaf extraction across arbitrary nested JSON maps and slices for both `raw` and `healed`.
- [ ] Verify provenance for **every** scalar value present in `healed`:
  - **Numbers:** Must match a source numeric leaf within epsilon (`1e-6`), OR match an allowed explicit unit-scale factor (`×100` / `÷100` for major↔minor currency units, configurable via `ProvenanceOptions`).
  - **Strings (IDs, emails, enums, codes):** Must trace to a source scalar leaf (exact, trimmed, case-normalized, or explicitly declared enum/mapping token); reject fabricated strings.
  - **Booleans:** Must trace to a source boolean or explicit boolean-like token (`"true"`, `"1"`, `"online"`, `"approved"`, `"verified"`, etc., configurable).
- [ ] Return rich `GuardrailReport` listing conserved paths, unverified/fabricated target paths, and exact veto reason.

### 1.3 Security & Demo Server Isolation (`internal/demo/`, `internal/forwarder/`, `internal/gateway/`)
- [ ] Move demo-only contracts (`checkout`, `inventory`, `telemetry`), `GetChaosPresets()`, simulated upstreams, and deterministic offline fallback out of core library into `internal/demo/`.
- [ ] **Implement SSRF protection in `internal/forwarder/forwarder.go`** (critical before exposing BYOA `X-Target-URL` on public Cloud Run):
  - Restrict schemes strictly to `http://` and `https://`.
  - Resolve DNS and validate peer IPs inside a custom `net.Dialer` `Control` / `DialContext` hook before connecting.
  - Block loopback (`127.0.0.0/8`, `::1`), RFC1918 private networks (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`), CGNAT (`100.64.0.0/10`), link-local / cloud metadata (`169.254.0.0/16` including GCP `169.254.169.254`, `fe80::/10`), IPv6 ULA (`fc00::/7`), and unspecified/multicast ranges.
- [ ] **Fix HTTP status semantics, CORS allowlist & per-IP rate limiting in `internal/gateway/router.go`:**
  - Add per-IP token-bucket rate limiting (e.g., 5 live Gemini synthesis requests/min/IP, 60 total requests/min/IP) alongside the global circuit breaker.
  - Separate interactive workbench JSON inspection endpoint (`/api/sandbox/execute` returning full `IncidentRecord` telemetry with accurate status or explicit sandbox envelope) from transparent proxy endpoint (`/proxy/{service}` returning authentic upstream/veto HTTP status codes `200`/`400`/`422`).
  - Configure a clean CORS allowlist (`https://jotadebeese.com`, `https://neuroproxy.jotadebeese.com`, and local dev origins) so the native portfolio mini-workbench on `jotadebeese.com` can call the live Cloud Run Go API securely.

### 1.4 Tests, Benchmarks, License & CI
- [ ] Add `guardrail_test.go`: table-driven tests covering numbers, unit scaling (`×100`), strings, emails, IDs, booleans, nested objects/arrays, and hallucination injection vectors.
- [ ] Add `middleware_test.go`: tests for `ModeShadow` (non-mutating + `OnDrift` fired + upstream status preserved), `ModeHeal` (heals `400` → `200`, caches rule, vetoes `422`), `ModeBypass`, and `MaxBodyBytes` enforcement.
- [ ] Add `export_test.go`: verify `ExportGoMiddleware()` output parses cleanly with `go/parser.ParseFile`.
- [ ] Add `forwarder_test.go`: verify SSRF guard blocks `127.0.0.1`, `10.0.0.1`, `169.254.169.254`, and `file://`.
- [ ] Add `pkg/neuroproxy/redis/redis_test.go`: mock RESP server test verifying payloads > 4KB and `AUTH`.
- [ ] Add `pkg/neuroproxy/bench_test.go`: benchmarks for `ComputeSchemaFingerprint`, `ApplyRule`, `VerifyValueConservation`, and cached hot-path `Process`.
- [ ] Add `LICENSE` (MIT).
- [ ] Add `.github/workflows/ci.yml`:
  - `go vet ./...`
  - `go test -race -v ./...`
  - `go test -bench=. -benchmem ./pkg/neuroproxy/...`
  - `go build ./cmd/neuroproxy`
  - `cd frontend && npm ci && npm run build`
- [ ] Rewrite `README.md` with honest engineering framing, 10-line `pkg/neuroproxy` middleware snippet, Shadow vs. Active Heal guide, real `go test -bench` output, and accurate stack badges.

**Phase 1 Verification Gate:**
```bash
go vet ./...
go test -race -v ./...
go test -bench=. -benchmem ./pkg/neuroproxy/...
go build ./cmd/neuroproxy
```

---

## 4. Phase 2 — Dev-Tool Landing, Interactive Workbench & Cloud Run Deploy (`neuroproxy.jotadebeese.com`)

### 2.1 `jotadebeese.com` Design System Overhaul & Two-Route Architecture (`frontend/`)
- [ ] Replace `Plus Jakarta Sans`, generic `#0f1524` slate cards, heavy drop shadows, and `canvas-confetti` with the `jotadebeese.com` design tokens:
  - **Light Canvas:** `#eeeeee` | **Dark Canvas:** `#181411`
  - **Light Text:** `#181411` | **Dark Text:** `#cecece`
  - **Signature Brand Accent:** `#ff9900` (Warm Orange)
  - **Borders & Surfaces:** `#cecece`, subtle `border-dashed border-[#cecece]`, muted paper `#e6d9d1`
  - **Typography:** `DM Sans` (UI/body), `Roboto` (headings, `-0.02em` tracking, Light `200` display / `600` subheaders), `JetBrains Mono` (JSON payloads, diffs, Go snippets)
- [ ] Remove the old hackathon `StoryWalkthrough.tsx` pitch deck and split the SPA into a clean two-route dev-tool architecture (mirroring Go Playground / Turso / Forthweb):
  - **`/` (Developer Landing & Quickstart):** Compact, zero-fluff engineering hero, 1-click copy `go get github.com/Jotadebeese/neuroproxy/pkg/neuroproxy` bar, primary **"Open Workbench"** CTA, 10-line `pkg/neuroproxy` Go `net/http` middleware example, 3 core architectural pillars (*Shadow Mode by Default*, *`<0.2ms` Compiled Rule Cache*, *Value Conservation Guardrail*), real `go test -bench` numbers, and links to GitHub, `pkg.go.dev`, and `jotadebeese.com`.
  - **`/workbench` (Full-Screen Interactive Tool):** Full interactive playground (`Shadow` / `Active Heal` / `Bypass` toggle, 4 presets + collapsible SSRF-guarded BYOA external URL drawer, 5-stage trace, live diff, compiled LRU rules table, 10x cache burst, and dynamic **"Use in Go"** snippet drawer).

### 2.2 Workbench UX Upgrades
- [ ] Add 3-way execution mode toggle in the top bar: **Shadow Mode (Default)** | **Active Heal** | **Bypass (Raw)**.
- [ ] Curate 4 crisp interactive presets:
  1. *Webhook Schema Drift* (nested Spanish keys + float dollars → integer cents)
  2. *Multi-Turn Compliance Cascade* (`400` drift healed → `409` KYC turn 2)
  3. *Hallucination Guardrail Veto* (omitted price → `422` provenance veto)
  4. *10x Compiled Cache Burst* (demonstrating `<0.2ms` hot-path rule playback)
- [ ] Keep BYOA `X-Target-URL` input in a clean collapsible drawer with clear note about SSRF protection.
- [ ] Add **"Use in Go" Drawer / Tab**: renders a live, copyable `pkg/neuroproxy` `http.Handler` integration snippet that updates dynamically with the selected mode (`ModeShadow` vs `ModeHeal`) and links to GitHub, `pkg.go.dev`, and `jotadebeese.com`.
- [ ] Display honest latency comparison (Cold LLM synthesis vs. Compiled LRU Cache playback + real `go test -bench` baseline).

### 2.3 Cloud Run Hardening & Custom Domain (`neuroproxy.jotadebeese.com`)
- [ ] Update `Dockerfile` to copy `pkg/`, `cmd/`, `internal/`, and `frontend/out/`, producing a `<20MB` Alpine/distroless image.
- [ ] Update `cloudbuild.yaml`:
  - Run `npm ci && npm run build` inside `frontend/`.
  - Configure `--min-instances=0`, `--max-instances=2`, `--cpu=1`, `--memory=512Mi`.
  - Mount `GEMINI_API_KEY` via GCP Secret Manager (`--set-secrets=GEMINI_API_KEY=gemini-api-key:latest`).
- [ ] Deploy updated container to Cloud Run (`us-central1`).
- [ ] Map custom domain `neuroproxy.jotadebeese.com` (DNS `CNAME`/`A` records + Google-managed TLS certificate).
- [ ] Smoke-test live HTTPS endpoint: UI light/dark themes, Shadow/Heal/Bypass modes, `422` veto, and verify SSRF guard rejects `http://169.254.169.254/latest/meta-data/`.

---

## 5. Phase 3 — Open-Source Release (`v0.1.0`), Portfolio Launch & Career Hub Sync

### 3.1 Open-Source Release (`github.com/Jotadebeese/neuroproxy`)
- [ ] Audit `git status` and commit history; ensure zero `.env` or secret leaks.
- [ ] Push clean `main` branch and verify GitHub Actions CI passes green.
- [ ] Create annotated tag `v0.1.0` and publish GitHub Release with release notes and real `go test -bench` table.
- [ ] Request and verify indexing at `https://pkg.go.dev/github.com/Jotadebeese/neuroproxy/pkg/neuroproxy`.
- [ ] Configure GitHub repository metadata: description, homepage (`https://neuroproxy.jotadebeese.com`), and topics (`go`, `golang`, `http-middleware`, `schema-drift`, `api-gateway`, `llm`, `gemini`, `cloud-run`).
- [ ] *(Optional)* Publish multi-arch container image to `ghcr.io/jotadebeese/neuroproxy:0.1.0` via GitHub Actions on tag push.

### 3.2 `jotadebeese.com` Portfolio Showcase (Forthweb Pattern + Native Live Tester)
- [ ] Build a **Native Live-Runner Mini-Workbench** inside `jotadebeese.com/projects/neuroproxy` (mounted inside the portfolio's frosted tray): preset picker + `Shadow`/`Heal`/`Bypass` toggle + **Run on Live Go Engine** button sending `fetch()` requests directly to `https://neuroproxy.jotadebeese.com/api/...` and displaying real Go latency, `GuardrailReport`, and JSON diff, plus an **"Open Full Workbench →"** CTA linking to `https://neuroproxy.jotadebeese.com/workbench` (mirroring Forthweb's dual-access UX while executing 100% on the real Go binary).
- [ ] Record a crisp 16:9 60fps loop walkthrough video (`neuroproxy-workbench.mp4` / `.webm`) showing Shadow Mode drift detection → Guardrail Veto → Active Heal → 10x `<0.2ms` cache burst.
- [ ] Add **NeuroProxy** Bento card under **Projects & Products** on `jotadebeese.com` alongside **Forthweb** with:
  - Primary CTA: `Launch Sandbox` → `https://neuroproxy.jotadebeese.com` (`Open Workbench` → `/workbench`)
  - Secondary links: `GitHub / pkg.go.dev` & `Case Study` → `/projects/neuroproxy`
  - Stack tags: `Go`, `net/http`, `Gemini`, `Cloud Run`
- [ ] Author `/projects/neuroproxy` engineering case study covering:
  - Why Shadow Mode is the default over blind inline mutation.
  - Cold-path LLM synthesis vs. hot-path compiled LRU rule playback.
  - Recursive scalar Value Conservation math and SSRF/Denial-of-Wallet guards.
  - Real `go test -bench` & `-race` verification data.

### 3.3 Career Profile & Master Hub Sync
- [ ] Add NeuroProxy under `Personal Projects` in [`master_CV_database.md`](file:///G:/My%20Drive/road-to-a-proper-job/database/master_CV_database.md) with truthful, verified bullets.
- [ ] Update `Approved Keyword Reframes` in `master_CV_database.md` and move **Unit testing**, **GitHub Actions**, and **CI/CD** out of `Not Claimable` once Phase 1 CI is green on GitHub.
- [ ] Log milestone completion in the active monthly execution log in `G:\My Drive\road-to-a-proper-job\daily\` and check off items in `G:\My Drive\road-to-a-proper-job\daily\TASK_BANK.md`.

---

## 6. Pre-Publish Senior Engineer Code Review Checklist

| Gate | Verification Criteria | Status |
| :--- | :--- | :--- |
| **Docs ↔ Code Parity** | Zero overclaims in `README.md` or portfolio copy (versions, status codes, guardrail scope, benchmarks all verified against code) | [ ] |
| **Go Race & Vet** | `go vet ./...` and `go test -race -v ./...` pass 100% in CI | [ ] |
| **Library Ergonomics** | `pkg/neuroproxy` imports cleanly with zero external Go module dependencies; `pkg.go.dev` renders clean docstrings | [ ] |
| **Generated Code Validity** | `ExportGoMiddleware()` output passes `go/parser.ParseFile` in unit tests | [ ] |
| **SSRF & Cost Protection** | `169.254.169.254` / `127.0.0.1` / `10.0.0.0/8` blocked by `forwarder`; Cloud Run capped at `max-instances=2` + per-IP rate limit | [ ] |
| **Brand & UX Polish** | `neuroproxy.jotadebeese.com/` dev-tool landing, `/workbench` full app, and cross-origin live execution from `jotadebeese.com/projects/neuroproxy` work cleanly in `#eeeeee`/`#181411` + `#ff9900` theme (Light & Dark) | [ ] |
