from support_agent import classify_issue

issue = input("Describe your issue: ")

result = classify_issue(issue)

print("\nAssigned Team:", result["team"])
print("Severity:", result["severity"])

print("\nTroubleshooting Steps:")

for step in result["steps"]:
    print("-", step)