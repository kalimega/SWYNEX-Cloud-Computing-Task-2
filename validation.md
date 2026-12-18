# Validation Report

## T01 – Normal Input

Expected Result:
Application should accept valid input and deploy successfully.

Observed Result:
Application returned successful deployment status.

Status: PASS

Evidence:
Successful POST request response and demo-output.json.
## T02 – Missing Input

Expected Result:
Application should reject input when a required field is missing.

Observed Result:
Application returned "Missing field: storage_gb".

Status: PASS

Evidence:
PowerShell POST request response.
