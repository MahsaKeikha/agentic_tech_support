from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional
from config import AgentConfig
from memory import SupportMemory
from llm_client import LLMClient
from agents.intake_agent import IntakeAgent
from agents.classifier_agent import ClassifierAgent
from agents.knowledge_agent import KnowledgeAgent
from agents.diagnostic_agent import DiagnosticAgent
from agents.responder_agent import ResponderAgent
from agents.escalator_agent import EscalatorAgent
from agents.policy_agent import PolicyAgent
from agents.qa_agent import QAAgent


@dataclass
class TicketRunReport:
    ticket_id: str
    steps: List[str] = field(default_factory=list)
    ok: bool = True

    def log(self, msg: str) -> None:
        self.steps.append(msg)
        print(f"[tech-support] {msg}")


class SupportOrchestrator:
    def __init__(self, config: Optional[AgentConfig] = None):
        self.config = config or AgentConfig()
        self.config.ensure_dirs()
        self.memory = SupportMemory()
        self.llm = LLMClient(self.config)
        self.intake = IntakeAgent(self.config, self.memory, self.llm)
        self.classifier = ClassifierAgent(self.config, self.memory, self.llm)
        self.knowledge = KnowledgeAgent(self.config, self.memory, self.llm)
        self.diagnostic = DiagnosticAgent(self.config, self.memory, self.llm)
        self.responder = ResponderAgent(self.config, self.memory, self.llm)
        self.escalator = EscalatorAgent(self.config, self.memory, self.llm)
        self.policy = PolicyAgent(self.config, self.memory, self.llm)
        self.qa = QAAgent(self.config, self.memory, self.llm)

    def run(self, ticket_id: str, *, ship: bool = False) -> TicketRunReport:
        report = TicketRunReport(ticket_id=ticket_id)
        pipeline = [
            ("intake", lambda: self.intake.run(ticket_id)),
            ("classifier", lambda: self.classifier.run(ticket_id)),
            ("knowledge", lambda: self.knowledge.run(ticket_id)),
            ("diagnostician", lambda: self.diagnostic.run(ticket_id)),
            ("responder", lambda: self.responder.run(ticket_id)),
            ("escalator", lambda: self.escalator.run(ticket_id)),
            ("policy", lambda: self.policy.run(ticket_id)),
            ("qa", lambda: self.qa.run(ticket_id)),
        ]
        for name, fn in pipeline:
            r = fn()
            report.log(f"{name}: {'ok' if r.ok else 'FAIL'}")
            if not r.ok:
                report.ok = False
                return report
        if ship:
            self.memory.write_export(
                f"{ticket_id}_APPROVED_TO_SEND.txt",
                f"Human approved send for {ticket_id}. Integrate with real helpdesk to deliver.\n",
            )
            report.log("APPROVED TO SEND — wire to helpdesk only after human confirmation")
        else:
            report.log("HUMAN SEND GATE: review drafts + QA report, then re-run with --ship")
        return report
