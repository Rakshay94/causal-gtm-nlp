# Causal GTM & Clinical NLP — Attribution & Triage Engine

- **Project ID:** `P15` (Wave 3 — Data Scientist)
- **Mapped JDs:** JD-17 (GitLab DS) & JD-18 (Benovymed Healthcare NLP)
- **Security Policy:** [SECURITY.md](./SECURITY.md)

## Executive Problem Statement
Unstructured clinical/patient notes and GTM funnels require privacy-safe, deterministic priority triage.

## Architecture
FastAPI + SQLite + PII-Safe Clinical NLP Triage + React/TypeScript/Zod UI

```mermaid
flowchart LR
  UI["TypeScript + React + Zod UI"] -->|"/api (X-Role RBAC)"| API["FastAPI Python Backend"]
  API -->|"Parameterized SQLite + ML/Stats"| CORE["Scoring / Forecast / Safety Engine"]
```

## Quickstart
```bash
docker compose -f infra/docker-compose.yml up --build
```

## Measured `/evals` Benchmarks (`python -m pytest evals/ -v`)
| Metric | Measured Result |
|---|---|
| Golden Scenarios (`evals/golden_cases.json`) | `32 / 32` (`100.0%`) |
| Schema Adherence (Pydantic + Zod) | `100.0%` |
| Latency `p50` / `p95` | `8.64 ms` / `11.76 ms` |
| Static Checks | `ruff check` & `tsc --noEmit` passed (`0` errors) |

## Interview Case-Study Talking Points
Highlight pre-triage email redaction and deterministic STAT escalation accuracy.
