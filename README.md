# Agentic Tech Support

Multi-agent **technical support** system for a product company: ticket intake, classification, knowledge-base retrieval, diagnosis, response drafting, escalation, policy checks, and human ship gates.

## Quick start

```bash
cd agentic_tech_support
python3 run_ticket.py --ticket T-1001 --offline
```

Live:

```bash
export ANTHROPIC_API_KEY=sk-...
python3 run_ticket.py --ticket T-1001 --live
```

## Agents

| Agent | Role |
|-------|------|
| Intake | Normalize ticket, extract product/version/impact |
| Classifier | Category, priority, sentiment, routing hint |
| Knowledge | Retrieve relevant KB articles / runbooks |
| Diagnostician | Stepwise troubleshooting plan from symptoms + KB |
| Responder | Customer-facing reply draft (clear, calm, actionable) |
| Escalator | Decide when to escalate + handoff package |
| Policy | Tone, privacy, commitment-language checks |
| QA | Final support quality review before send |

## Human gate

Replies are **not sent** unless you pass `--ship`. Agents draft; humans approve.
