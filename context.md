## Problem

Build an educational AI Doctor “simulator” that conducts a symptom-intake conversation, offers a short differential diagnosis, and provides clear red-flag guidance—without presenting itself as a licensed clinician.

## Appetite

Medium

## Solution direction

- Drive behavior fromagent.yaml(persona, policies, intake questions, output format, red flags)
- Implement a minimal runner that loads config, validates it, and starts a chat session
- Keep responses structured (Summary → Possibilities → Red flags → What you can do now → Questions)
## Open questions

- Target runtime/framework: custom CLI, web app, Autogen, CrewAI, or something else?
- Preferred provider/model (OpenAI, Anthropic, local)?
- Any required memory/storage (none vs. per-session vs. persisted)?
- Do you want multilingual support?
## Decisions

- Config file lives at~/Omni/Workspace/agent.yaml
## Out of scope

- Clinical decision support or definitive diagnosis
- Prescription dosing for prescription-only medications
- Emergency services integration