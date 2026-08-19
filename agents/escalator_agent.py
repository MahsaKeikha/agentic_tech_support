from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Escalator agent.
Decide whether to escalate now or after customer tries steps. Build a handoff package if escalating.
"""


class EscalatorAgent(BaseAgent):
    name = "escalator"

    def run(self, ticket_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Ticket {ticket_id}\n\n"
            f"## Classification\n{self.memory.read_note(f'{ticket_id}_classification')}\n\n"
            f"## Diagnosis\n{self.memory.read_note(f'{ticket_id}_diagnosis')}\n\n"
            f"Assess escalation."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{ticket_id}_escalation", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
