# ====================================================================
#                    JIRA API - SINGLE FILE DOCUMENT
# ====================================================================
# 
# JIRA BASICS:
# JIRA is a tool to track Tasks, Bugs, Stories for a team.
# 
# KEY TERMS:
# Project   = Container. Example: AI
# Issue     = Single ticket. Example: AI-12
# Status    = To Do -> In Progress -> Done
# Comment   = Notes added to a ticket
#
# SETUP:
# 1. pip install jira
# 2. Get API Token: https://id.atlassian.net/manage-profile/security/api-tokens
#
# ====================================================================

#from jira import JIRA

# 1. CONFIG - PUT YOUR DETAILS HERE
#JIRA_SERVER = "https://yourcompany.atlassian.net"  # Your JIRA URL
#JIRA_EMAIL = "you@company.com"                     # Your JIRA email
#JIRA_TOKEN = "your_api_token_here"                 # Your API Token
#JIRA_PROJECT = "AI"                                # Project Key

#
#  2. CONNECT TO JIRA
#jira = JIRA(server=JIRA_SERVER, basic_auth=(JIRA_EMAIL, JIRA_TOKEN))
#print("Connected to JIRA")

# 3. CREATE A NEW TICKET
#new_issue = jira.create_issue(
    #project=JIRA_PROJECT,
    #summary="Test ticket from Python",
    #description="This ticket was created using Python JIRA API",
    #issuetype={"name": "Task"}  # Options: Task, Bug, Story
#)
#print("Ticket Created:", new_issue.key)
#print("Link:", JIRA_SERVER + "/browse/" + new_issue.key)

# 4. ADD COMMENT TO THE TICKET
#jira.add_comment(new_issue.key, "This is an automated comment from Python")
#print("Comment added to", new_issue.key)

# 5. GET TICKET DETAILS
#issue = jira.issue(new_issue.key)
#print("Summary:", issue.fields.summary)
#print("Status:", issue.fields.status.name)

# 6. CHANGE STATUS TO DONE
# If this fails, check your workflow in JIRA settings
#jira.transition_issue(new_issue.key, "Done")
#print("Ticket moved to Done")

# ====================================================================
# END OF FILE
# ====================================================================