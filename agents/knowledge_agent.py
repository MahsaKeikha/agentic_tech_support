from agents.base import BaseAgent, AgentResult
from tools.kb_tools import search_kb

SYSTEM = """You are the Knowledge agent.
Given ticket intake and KB search hits, select the most relevant articles and quote key steps.
Do not invent KB articles.
"""


class KnowledgeAgent(BaseAgent):
    name = "knowledge"

    def run(self, ticket_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        intake = self.memory.read_note(f"{ticket_id}_intake")
        ticket = self.memory.read_ticket(ticket_id)
        query = f"{intake}\n{ticket}"[:500]
        hits = search_kb(query)
        hit_text = "\n\n".join(f"### {n} (score {s})\n{snip}" for n, s, snip in hits) or "(no KB hits)"
        user = f"Ticket {ticket_id}\n\n## Intake\n{intake}\n\n## KB search hits\n{hit_text}\n\nSelect and summarize relevant KB."
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{ticket_id}_kb", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        result.artifacts["hits"] = [h[0] for h in hits]
        return result
