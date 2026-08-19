from agents.base import BaseAgent, AgentResult
from tools.checklist_tools import load_checklist, checklist_report

SYSTEM = """You are the QA agent for support replies.
Score clarity, correctness of steps, empathy, and completeness. Recommend send / revise.
"""


class QAAgent(BaseAgent):
    name = "qa"

    def run(self, ticket_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Ticket {ticket_id}\n\n"
            f"## Reply\n{self.memory.read_draft(f'{ticket_id}_reply')}\n\n"
            f"## Policy notes\n{self.memory.read_note(f'{ticket_id}_policy')}\n\n"
            f"## Escalation\n{self.memory.read_note(f'{ticket_id}_escalation')}\n\n"
            f"QA review."
        )
        resp = self._complete(SYSTEM, user)
        items = load_checklist("send_gate.md")
        text = resp.text
        if items:
            text += "\n\n" + checklist_report(items)
        path = self.memory.write_export(f"{ticket_id}_qa_report.md", text)
        result.output = text
        result.artifacts["path"] = str(path)
        result.add("QA complete — human send gate required")
        return result
