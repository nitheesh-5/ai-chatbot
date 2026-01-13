from pathlib import Path

# Load data ONCE at import time
BASE_DIR = Path(__file__).resolve().parent

RESUME_TEXT = (BASE_DIR / "data" / "resume.txt").read_text(encoding="utf-8")
PORTFOLIO_TEXT = (BASE_DIR / "data" / "portfolio.txt").read_text(encoding="utf-8")

MAX_CONTEXT_CHARS = 1200  # safe for FLAN models


def build_context(intent: str) -> str:
    if intent == "skills":
        context = RESUME_TEXT

    elif intent == "projects":
        context = PORTFOLIO_TEXT

    else:
        context = RESUME_TEXT + "\n\n" + PORTFOLIO_TEXT

    # Hard truncate to avoid token overflow
    return context[:MAX_CONTEXT_CHARS]
