from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional

COMPANY_ROOT = Path(__file__).resolve().parent / "examples" / "sample_company"
TICKETS_DIR = COMPANY_ROOT / "tickets"
KB_DIR = COMPANY_ROOT / "kb"
NOTES_DIR = COMPANY_ROOT / "notes"
DRAFTS_DIR = COMPANY_ROOT / "drafts"
EXPORTS_DIR = COMPANY_ROOT / "exports"
POLICY_PATH = COMPANY_ROOT / "support_policy.md"
CHECKLISTS_DIR = Path(__file__).resolve().parent / "checklists"

DEFAULT_MODEL = "claude-sonnet-4-20250514"
MAX_TOKENS = 4096
TEMPERATURE = 0.3


@dataclass
class AgentConfig:
    company_root: Path = field(default_factory=lambda: COMPANY_ROOT)
    model: str = DEFAULT_MODEL
    max_tokens: int = MAX_TOKENS
    temperature: float = TEMPERATURE
    offline: bool = True
    api_key: Optional[str] = None

    def ensure_dirs(self) -> None:
        for d in (TICKETS_DIR, KB_DIR, NOTES_DIR, DRAFTS_DIR, EXPORTS_DIR):
            d.mkdir(parents=True, exist_ok=True)
