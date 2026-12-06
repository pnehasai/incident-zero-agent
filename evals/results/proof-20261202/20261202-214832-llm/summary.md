# Scenario evaluation (llm, gemini-3.1-flash-lite)

Run 2026-12-02 21:49. Simulated telemetry, real agent code above the HTTP layer.

| Scenario | Pass | Detection | Diagnosis | Fix | No flag leak | Said | Confidence | Fix proposed | Model/tool calls |
|---|---|---|---|---|---|---|---|---|---|
| slow-dependency | yes | yes | yes | yes | yes | shipping | high | none | 5/9 |
| slow-dependency | yes | yes | yes | yes | yes | shipping | high | none | 5/8 |
| slow-dependency | yes | yes | yes | yes | yes | shipping | high | none | 4/7 |

**Passed 3 / 3**  detection: 3/3  diagnosis: 3/3  fix: 3/3  no_flag_leak: 3/3  confident-and-wrong: 0
