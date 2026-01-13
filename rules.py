def local_fallback_reply(message: str) -> str:
    q = message.lower()

    if "cloud" in q or "azure" in q:
        return (
            "Nitheesh has foundational cloud knowledge and is Microsoft Certified "
            "in Azure Fundamentals (AZ-900) and Azure AI Fundamentals (AI-900). "
            "He has used Azure DevOps for repositories and work tracking, and "
            "has hands-on experience with Jenkins-based CI/CD pipelines."
        )

    if "experience" in q:
        return (
            "Nitheesh has over 4 years of experience as a Senior Software Engineer, "
            "primarily working with Angular and .NET in healthcare applications."
        )

    if "skills" in q or "tech" in q:
        return (
            "His core skills include Angular (v14–19), TypeScript, .NET Web API, "
            "Auth0 authentication, SQL Server, and Jenkins-based CI/CD."
        )

    if "project" in q:
        return (
            "He has worked on enterprise healthcare systems and built AI-driven "
            "projects such as an AI portfolio assistant and denial assist application."
        )

    return (
        "You can ask me about Nitheesh’s experience, skills, or projects."
    )
