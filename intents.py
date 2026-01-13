def detect_intent(text: str) -> str:
    q = text.lower()

    if any(k in q for k in [
        "skill", "skills", "tech", "stack", "framework",
        "cloud", "azure", "aws", "gcp", "devops", "ci/cd"
    ]):
        return "skills"

    if any(k in q for k in [
        "experience", "work", "company", "role", "years"
    ]):
        return "experience"

    if any(k in q for k in [
        "project", "projects", "portfolio", "assistant", "built"
    ]):
        return "projects"

    return "general"
