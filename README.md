# F04 | Agentic Tech Support

A reference implementation of a governed multi-agent technical-support system for product companies. The repository demonstrates how specialized agents can collaborate across ticket intake, triage, knowledge retrieval, diagnosis, response drafting, escalation, policy review, QA, and a final human send gate.

This repository is part of the Agentic AI Library and is intended for education, engineering practice, architecture study, support-operations prototyping, and adaptation into larger customer-support systems.

## What this system does

The workflow starts from a support ticket and turns it into an auditable support package. Rather than asking one general-purpose agent to classify, troubleshoot, answer, and approve the same ticket, the system separates those responsibilities into dedicated agents with visible intermediate artifacts.

A typical run can:

- normalize a ticket and extract product, version, symptoms, and impact
- assign category, priority, sentiment, and routing hints
- retrieve relevant knowledge-base material
- build a troubleshooting plan from symptoms and available evidence
- draft a customer-facing reply
- decide whether escalation is needed
- prepare an escalation handoff package
- check policy, privacy, tone, and commitment language
- perform a final QA review
- stop before any outbound send until a human explicitly approves it

## Multi-agent architecture

| Agent | Responsibility | Typical output |
|---|---|---|
| Intake Agent | Normalize the incoming ticket and extract key context | intake note |
| Classifier Agent | Assign category, priority, sentiment, and routing guidance | classification note |
| Knowledge Agent | Retrieve relevant KB articles and runbooks | KB evidence note |
| Diagnostic Agent | Build a stepwise troubleshooting hypothesis and plan | diagnosis note |
| Responder Agent | Draft a clear customer-facing response | reply draft |
| Escalator Agent | Determine whether specialist escalation is required | escalation decision and handoff |
| Policy Agent | Check privacy, tone, promises, and support-policy constraints | policy review |
| QA Agent | Perform the final quality review before human approval | QA report |

The architecture keeps retrieval, diagnosis, customer communication, escalation, and release control separate so each stage can be evaluated independently.

## End-to-end workflow

A typical ticket moves through the following sequence:

1. Intake normalizes the ticket.
2. Classification identifies urgency and routing.
3. Knowledge retrieval gathers relevant support evidence.
4. Diagnosis creates the troubleshooting approach.
5. Response drafting converts the diagnosis into customer-facing language.
6. Escalation logic determines whether the case should remain in standard support or move to a specialist team.
7. Policy review checks privacy, tone, and unsupported commitments.
8. QA performs the final pre-send review.
9. The workflow stops at the human send gate unless `--ship` is explicitly provided.

This separation prevents a draft response from becoming an outbound action merely because an earlier agent produced plausible text.

## Repository structure

```text
agentic_tech_support/
  README.md
  config.py
  memory.py
  llm_client.py
  orchestrator.py
  run_ticket.py
  agents/
    intake_agent.py
    classifier_agent.py
    knowledge_agent.py
    diagnostic_agent.py
    responder_agent.py
    escalator_agent.py
    policy_agent.py
    qa_agent.py
  tools/
  checklists/
    send_gate.md
  examples/
    sample_company/
      tickets/
      kb/
      notes/
      drafts/
      exports/
      support_policy.md
```

## Quick start

Run the sample ticket in offline mode:

```bash
python3 run_ticket.py --ticket T-1001 --offline
```

Run with the configured live model client:

```bash
export ANTHROPIC_API_KEY=your_key_here
python3 run_ticket.py --ticket T-1001 --live
```

Offline mode is useful for studying orchestration and artifact flow without relying on an external model API.

## Inputs

Typical inputs include:

```text
Ticket identifier
Customer problem statement
Product and version information
Business impact or severity
Knowledge-base articles
Support policy
Known troubleshooting history
Privacy or account constraints
```

The example workspace under `examples/sample_company/` contains a sample ticket, support policy, KB documents, notes, draft response, QA report, and approval marker.

## Outputs and artifact flow

A run can create artifacts such as:

```text
notes/T-1001_intake.md
notes/T-1001_classification.md
notes/T-1001_kb.md
notes/T-1001_diagnosis.md
notes/T-1001_escalation.md
notes/T-1001_policy.md
drafts/T-1001_reply.md
exports/T-1001_qa_report.md
exports/T-1001_APPROVED_TO_SEND.txt
```

The approval marker is written only after the explicit human send gate. The reference implementation does not independently send the customer message.

## Human send gate

The repository includes `checklists/send_gate.md` to separate preparation from outbound communication.

Before approving a response, the human reviewer should confirm that the diagnosis is supported by available evidence, the response does not expose sensitive information, unsupported promises have been removed, escalation requirements have been handled, and the proposed response is appropriate for the customer and business context.

The key governance pattern is that agents may prepare a response package, but a consequential external action remains under human control.

## Failure handling

The pipeline is designed around explicit stages and artifacts. A production adaptation should stop or escalate when critical context is missing, when the diagnostic evidence is weak, when the ticket exceeds the supported scope, or when policy and QA findings remain unresolved.

Escalation should be treated as a valid outcome rather than a failure. A well-governed support system should know when not to continue troubleshooting autonomously.

## How to use this repository as a reference

This repository is useful for teams designing support systems that need more control than a single chatbot prompt. Reusable patterns include:

- specialized agents for intake, diagnosis, response, policy, and QA
- retrieval separated from reasoning
- explicit escalation paths
- file-backed intermediate artifacts
- a support-policy review layer
- QA before release
- deterministic offline execution for architecture tests
- explicit human approval before customer communication

## Extension points

A production implementation can add:

- ticketing connectors such as Zendesk, ServiceNow, Jira Service Management, or Salesforce
- vector or hybrid KB retrieval
- product telemetry and logs
- customer/account context with access controls
- SLA and priority rules
- incident-management integration
- multilingual response agents
- structured diagnostic schemas
- automated evidence provenance
- specialist routing
- feedback and resolution-quality metrics
- secure outbound messaging behind approval controls

## Evaluation strategy

Useful evaluation dimensions include:

- classification accuracy
- KB retrieval precision and recall
- diagnostic correctness
- unsupported troubleshooting rate
- escalation precision and recall
- response clarity and usefulness
- policy violation rate
- privacy leakage rate
- QA defect detection
- correct enforcement of the human send gate
- ticket-resolution and reopen rates in production adaptations

## Appropriate use

Good uses include support-workflow prototyping, technical-support architecture education, internal support tooling, and research into governed multi-agent customer service.

Do not treat the system as a substitute for authorized support personnel when actions involve account changes, security events, financial commitments, regulated data, irreversible operations, or other high-impact decisions.

## Design principle

The central design principle is that good technical support is not one task. Triage, evidence retrieval, diagnosis, customer communication, escalation, policy review, and QA have different objectives and failure modes. Separating them into specialized agents creates clearer handoffs, better evaluation points, and stronger control over what reaches the customer.
