from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Responder agent for customer support.
Draft a clear, empathetic, actionable reply using the diagnostic plan.
No internal jargon, no guaranteed SLAs unless policy allows. Ask only needed follow-ups.
"""


class ResponderAgent(BaseAgent):
    name = "responder"

    def run(self, ticket_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Ticket {ticket_id}\n\n"
            f"## Policy\n{self.memory.read_policy()}\n\n"
            f"## Intake\n{self.memory.read_note(f'{ticket_id}_intake')}\n\n"
            f"## Diagnosis\n{self.memory.read_note(f'{ticket_id}_diagnosis')}\n\n"
            f"Draft customer reply."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_draft(f"{ticket_id}_reply", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
