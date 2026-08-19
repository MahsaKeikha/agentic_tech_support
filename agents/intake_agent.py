from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Intake agent for technical support.
Normalize the ticket: product, version, environment, symptom, impact, customer goal.
Output structured markdown. Do not invent facts not in the ticket.
"""


class IntakeAgent(BaseAgent):
    name = "intake"

    def run(self, ticket_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        raw = self.memory.read_ticket(ticket_id)
        if not raw:
            result.ok = False
            result.output = f"Ticket {ticket_id} not found"
            return result
        user = f"Ticket {ticket_id}:\n\n{raw}\n\nNormalize fields."
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{ticket_id}_intake", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
