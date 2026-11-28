import { z } from "zod";
export const NoteRespSchema = z.object({ note_id: z.string(), sanitized_text: z.string(), priority: z.enum(["STAT_ESCALATE", "ROUTINE_FOLLOWUP"]), latency_ms: z.number() });
