from jira import JIRA

JIRA_SERVER = "https://yourcompany.atlassian.net"
JIRA_EMAIL = "you@company.com"
JIRA_TOKEN = "xxxxxxxxxxxxxxxx"

jira = JIRA(server=JIRA_SERVER, basic_auth=(JIRA_EMAIL, JIRA_TOKEN))

issue = jira.create_issue(
    project="AI",
    summary="Login button not working",
    description="User cannot login. Button clicks but nothing happens.",
    issuetype={"name": "Task"}
)

print("Ticket created:", issue.key)
print("Link:", JIRA_SERVER + "/browse/" + issue.key)