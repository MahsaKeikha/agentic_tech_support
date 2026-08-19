from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Policy agent for support communications.
Check tone, privacy, commitment language, and prohibited promises against policy.
Return PASS/FAIL with notes.
"""


class PolicyAgent(BaseAgent):
    name = "policy"

    def run(self, ticket_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        reply = self.memory.read_draft(f"{ticket_id}_reply")
        user = (
            f"Ticket {ticket_id}\n\n## Policy\n{self.memory.read_policy()}\n\n"
            f"## Draft reply\n{reply}\n\nPolicy check."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{ticket_id}_policy", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
