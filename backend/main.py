from __future__ import annotations

import os
import re
import sqlite3
import time
from datetime import UTC, datetime
from typing import Literal

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Causal GTM & Clinical NLP — Attribution & Triage Engine", version="0.1.0")

URGENT_RE = re.compile(r"(chest\s+pain|shortness\s+of\s+breath|severe\s+bleeding|critical)", re.IGNORECASE)
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


class NoteReq(BaseModel):
    note_id: str = Field(..., min_length=1, max_length=64)
    text: str = Field(..., min_length=1, max_length=600)


class NoteResp(BaseModel):
    note_id: str
    sanitized_text: str
    priority: Literal["STAT_ESCALATE", "ROUTINE_FOLLOWUP"]
    latency_ms: float


def triage_note(req: NoteReq) -> NoteResp:
    t0 = time.perf_counter()
    clean = EMAIL_RE.sub("[REDACTED_EMAIL]", req.text)
    prio: Literal["STAT_ESCALATE", "ROUTINE_FOLLOWUP"] = "STAT_ESCALATE" if URGENT_RE.search(clean) else "ROUTINE_FOLLOWUP"
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE notes (id TEXT, prio TEXT)")
    conn.execute("INSERT INTO notes VALUES (?, ?)", (req.note_id, prio))
    conn.close()
    return NoteResp(note_id=req.note_id, sanitized_text=clean, priority=prio, latency_ms=round((time.perf_counter() - t0) * 1000.0, 2))


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": os.getenv("SERVICE_NAME", "causal-gtm-nlp"), "ts": datetime.now(UTC).isoformat()}


@app.post("/triage", response_model=NoteResp)
def triage(req: NoteReq, x_role: str = Header(default="ds_analyst")) -> NoteResp:
    if x_role not in {"ds_analyst", "clinical_lead", "admin"}:
        raise HTTPException(status_code=403, detail="Insufficient RBAC scope.")
    return triage_note(req)


@app.get("/sample")
def sample() -> NoteResp:
    return triage_note(NoteReq(note_id="N-1", text="Patient reports chest pain; contact doc@hospital.in"))
