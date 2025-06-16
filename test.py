Steps to Close a Code Scanning Alert
Get the Alert ID
You'll need the alert number (found in the alert URL or via the API).

Update the Alert State
Use the PATCH /repos/{owner}/{repo}/code-scanning/alerts/{alert_number} endpoint to change the state to "dismissed" and set the dismissal reason to "false positive".



# Use SSH to run a remote command that generates a PAT (if allowed)
# Example: If you have a trusted CI/CD system that can issue PATs
ssh user@your-server "gh auth login --with-token < your_pat.txt"





# Replace placeholders
ENTERPRISE_API="https://github.your-company.com/api/v3"
OWNER="your-org"
REPO="your-repo"
ALERT_NUMBER="123"  # From the alert URL
GITHUB_TOKEN="your_pat_here"

curl -X PATCH \
  -H "Authorization: token $GITHUB_TOKEN" \
  -H "Accept: application/vnd.github+json" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  "$ENTERPRISE_API/repos/$OWNER/$REPO/code-scanning/alerts/$ALERT_NUMBER" \
  -d '{
    "state": "dismissed",
    "dismissed_reason": "false positive"
  }'
  }'


curl -H "Authorization: token YOUR_PAT" \
  -H "Accept: application/vnd.github+json" \
  -X PATCH \
  "https://github.your-company.com/api/v3/repos/OWNER/REPO/code-scanning/alerts/123" \
  -d '{"state":"dismissed", "dismissed_reason":"false positive"}'

-------------------------------

# Replace placeholders
$ENTERPRISE_API = "https://github.your-company.com/api/v3"
$OWNER = "your-org"
$REPO = "your-repo"
$ALERT_NUMBER = "123"
$GITHUB_TOKEN = "your_pat_here"

$headers = @{
  Authorization = "token $GITHUB_TOKEN"
  Accept = "application/vnd.github+json"
  "X-GitHub-Api-Version" = "2022-11-28"
}

$body = @{
  state = "dismissed"
  dismissed_reason = "false positive"
} | ConvertTo-Json

Invoke-RestMethod -Method Patch `
  -Uri "$ENTERPRISE_API/repos/$OWNER/$REPO/code-scanning/alerts/$ALERT_NUMBER" `
  -Headers $headers `
  -Body $body

---------------------------------------


import requests
import time
from typing import List, Dict

# Configuration - Replace these values
GITHUB_ENTERPRISE_URL = "https://github.your-company.com/api/v3"  # Your GHES API URL
ORG_NAME = "your-org"             # Organization or username
REPO_NAME = "your-repo"           # Repository name
PAT = "your_personal_access_token"  # PAT with 'security_events' scope
TOOL_NAME = "CodeQL"              # Filter alerts by this tool (set to None for all tools)

# Headers for API requests
headers = {
    "Authorization": f"token {PAT}",
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28"
}

def get_all_open_alerts(tool_name: str = None) -> List[Dict]:
    """Fetch all open code scanning alerts with optional tool filtering"""
    alerts = []
    page = 1
    per_page = 100  # Max allowed by GitHub API
    
    while True:
        url = f"{GITHUB_ENTERPRISE_URL}/repos/{ORG_NAME}/{REPO_NAME}/code-scanning/alerts"
        params = {
            "state": "open",
            "per_page": per_page,
            "page": page
        }
        
        if tool_name:
            params["tool_name"] = tool_name
        
        try:
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
            
            page_alerts = response.json()
            alerts.extend(page_alerts)
            
            # Check if we've fetched all alerts
            if len(page_alerts) < per_page:
                break
                
            page += 1
            time.sleep(0.5)  # Avoid rate limiting
            
        except requests.exceptions.RequestException as e:
            print(f"Error fetching alerts (page {page}): {str(e)}")
            break
    
    return alerts

def dismiss_alert(alert_number: int) -> bool:
    """Dismiss a single alert as false positive"""
    url = f"{GITHUB_ENTERPRISE_URL}/repos/{ORG_NAME}/{REPO_NAME}/code-scanning/alerts/{alert_number}"
    data = {
        "state": "dismissed",
        "dismissed_reason": "false positive"
    }
    
    try:
        response = requests.patch(url, headers=headers, json=data)
        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        print(f"Error dismissing alert #{alert_number}: {str(e)}")
        return False

def main():
    print(f"Fetching open code scanning alerts for {ORG_NAME}/{REPO_NAME}...")
    print(f"Tool filter: {TOOL_NAME if TOOL_NAME else 'All tools'}")
    
    try:
        # Get all open alerts (filtered by tool if specified)
        alerts = get_all_open_alerts(TOOL_NAME)
        
        if not alerts:
            print("No matching open alerts found.")
            return
            
        print(f"Found {len(alerts)} matching open alerts. Starting dismissal...")
        
        # Process each alert
        success_count = 0
        for alert in alerts:
            alert_number = alert['number']
            rule_id = alert['rule']['id']
            tool = alert['tool']['name']
            
            print(f"Processing alert #{alert_number} - {rule_id} ({tool})...")
            
            if dismiss_alert(alert_number):
                success_count += 1
                print(f"✓ Successfully dismissed alert #{alert_number}")
            else:
                print(f"✗ Failed to dismiss alert #{alert_number}")
            
            time.sleep(0.5)  # Rate limit protection
        
        print(f"\nSummary:")
        print(f"Total alerts processed: {len(alerts)}")
        print(f"Successfully dismissed: {success_count}")
        print(f"Failures: {len(alerts) - success_count}")
        
    except Exception as e:
        print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    main()




