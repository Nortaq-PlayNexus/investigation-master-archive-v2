# Troubleshooting

| Symptom | Cause | What to do |
| --- | --- | --- |
| Voices silent | Browser exposes no speech voices, or voices are off | Enable Voices; use Edge/Chrome; install OS voices. The studio warns when fewer than two voices are available. |
| "Minds not answering" | Shared keyless endpoint throttled/unavailable | Wait, switch to in-browser minds, add a free key, or use your own endpoint. Status shows the real reason. |
| "Quota reached" | A lane hit its per-IP quota | Self-clears within ~5 minutes; or use in-browser minds. |
| In-browser model won't start | Browser lacks WebGPU | Use Chrome/Edge desktop or recent Android Chrome; the recovery panel offers cloud as fallback. |
| Scores disappeared | Store was malformed and quarantined | Original payload is preserved at `synapse_highscores_v1_quarantine`. |
| Dialogue repeats | Provider cache returned identical text | Prompts carry a random seed; near-duplicates are rejected and regenerated. If it persists, switch engines. |
| Turn seems stuck | All lanes cooling down | The buffer panel shows "ahead" seconds; retry is automatic. |
| Blank screen | Unhandled render error | Error boundary shows the message and a reload button. |
