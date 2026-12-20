from __future__ import annotations
import os
import re
from dataclasses import dataclass
from typing import Dict
from config import AgentConfig, DEFAULT_MODEL, MAX_TOKENS


@dataclass
class LLMResponse:
    text: str
    model: str
    offline: bool
    usage: Dict[str, int]


class LLMClient:
    def __init__(self, config: AgentConfig):
        self.config = config
        self.offline = config.offline or not (
            config.api_key or os.getenv("ANTHROPIC_API_KEY")
        )
        self._client = None
        if not self.offline:
            try:
                import anthropic

                self._client = anthropic.Anthropic(
                    api_key=config.api_key or os.getenv("ANTHROPIC_API_KEY")
                )
            except Exception:
                self.offline = True

    def complete(self, system: str, user: str, **kwargs) -> LLMResponse:
        if self.offline:
            return self._offline(system, user)
        model = kwargs.get("model") or self.config.model or DEFAULT_MODEL
        msg = self._client.messages.create(
            model=model,
            max_tokens=kwargs.get("max_tokens") or self.config.max_tokens or MAX_TOKENS,
            temperature=self.config.temperature,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
        text = "".join(b.text for b in msg.content if hasattr(b, "text"))
        return LLMResponse(
            text=text,
            model=model,
            offline=False,
            usage={
                "input_tokens": getattr(msg.usage, "input_tokens", 0),
                "output_tokens": getattr(msg.usage, "output_tokens", 0),
            },
        )

    def _offline(self, system: str, user: str) -> LLMResponse:
        role = "general"
        s = system.lower()
        for key in (
            "intake",
            "classifier",
            "knowledge",
            "diagnostic",
            "responder",
            "escalat",
            "policy",
            "qa",
        ):
            if key in s:
                role = key if key != "escalat" else "escalator"
                if key == "diagnostic":
                    role = "diagnostician"
                break
        tid = re.search(r"(T-\d+)", user)
        ticket = tid.group(1) if tid else "T-XXXX"
        templates = {
            "intake": (
                f"## Normalized ticket {ticket}\n"
                f"- Product: CloudSync Pro\n- Version: 4.2.1\n- Impact: single user, work blocked\n"
                f"- Symptom: login loop after SSO change\n- Environment: macOS 14, Chrome\n"
            ),
            "classifier": (
                f"## Classification {ticket}\n"
                f"- Category: authentication / SSO\n- Priority: P2\n- Sentiment: frustrated but constructive\n"
                f"- Route: identity tier-1 → escalate if IdP config suspected\n"
            ),
            "knowledge": (
                f"## KB hits {ticket}\n"
                f"1. kb_sso_login_loop.md — common after IdP certificate rotation\n"
                f"2. kb_clear_session.md — clear app + browser session\n"
                f"Relevance: high for symptom match\n"
            ),
            "diagnostician": (
                f"## Diagnostic plan {ticket}\n"
                f"1. Confirm error text / screenshot\n2. Verify IdP cert expiry window\n"
                f"3. Clear local session per KB\n4. Retry SSO; capture HAR if fails\n"
                f"5. Escalate to identity eng if still failing after session reset\n"
            ),
            "responder": (
                f"## Draft reply {ticket}\n\n"
                f"Hi — sorry for the login loop after the SSO change. Let's fix this quickly.\n\n"
                f"Please try: (1) fully quit CloudSync, (2) clear site data for our SSO domain, "
                f"(3) sign in again. If it still loops, reply with the exact error text and your IdP name "
                f"(Okta/Azure/Google).\n\nWe're here until this is resolved.\n"
            ),
            "escalator": (
                f"## Escalation assessment {ticket}\n"
                f"- Escalate now: no (try session reset first)\n"
                f"- Escalate if: fails after KB steps or enterprise-wide impact\n"
                f"- Handoff fields: product version, IdP, error string, timeline\n"
            ),
            "policy": (
                f"## Policy check {ticket}\n"
                f"- Tone: ok\n- No over-promise of SLA credits\n- No internal system names leaked\n"
                f"- Privacy: no full email dumps requested\n- Result: PASS with minor notes\n"
            ),
            "qa": (
                f"## QA review {ticket}\n"
                f"- Clarity: pass\n- Next steps: numbered and feasible\n- Empathy: present\n"
                f"- Ready to send: pending human approval\n"
            ),
            "general": f"[offline support] {user[:200]}\n",
        }
        text = templates.get(role, templates["general"])
        return LLMResponse(
            text=text,
            model="offline-standin",
            offline=True,
            usage={"input_tokens": 0, "output_tokens": len(text.split())},
        )
