from knowledge_base import knowledge

def classify_issue(issue):

    issue = issue.lower()

    for keyword in knowledge:

        if keyword in issue:

            return knowledge[keyword]

    return {
        "team": "General Support",
        "severity": "Low",
        "steps": ["Investigate issue"]
    }