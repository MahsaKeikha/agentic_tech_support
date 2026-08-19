from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Diagnostician agent.
Produce a numbered troubleshooting plan from intake + KB notes.
Safe, reversible steps first. Note when to escalate.
"""


class DiagnosticAgent(BaseAgent):
    name = "diagnostician"

    def run(self, ticket_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Ticket {ticket_id}\n\n"
            f"## Intake\n{self.memory.read_note(f'{ticket_id}_intake')}\n\n"
            f"## KB\n{self.memory.read_note(f'{ticket_id}_kb')}\n\n"
            f"Create diagnostic plan."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{ticket_id}_diagnosis", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
