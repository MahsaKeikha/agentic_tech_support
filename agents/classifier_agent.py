from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Classifier agent.
Assign category, priority (P1-P4), sentiment, and routing hint from intake notes.
"""


class ClassifierAgent(BaseAgent):
    name = "classifier"

    def run(self, ticket_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        intake = self.memory.read_note(f"{ticket_id}_intake")
        user = f"Ticket {ticket_id}\n\n## Intake\n{intake}\n\nClassify."
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{ticket_id}_classification", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
