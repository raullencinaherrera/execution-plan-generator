ACTION_CATALOG = {
    "validate_secret_exists": {
        "name": "Validate Secret Exists",
        "description": "Validate that the required secret exists before remediation.",
        "type": "script",
        "script": "scripts/validate_secret.py",
        "safe": True,
    },
    "refresh_token": {
        "name": "Refresh API Token",
        "description": "Refresh the API token used by the failed automation.",
        "type": "script",
        "script": "scripts/refresh_token.py",
        "safe": True,
    },
    "retry_failed_flow": {
        "name": "Retry Failed Flow",
        "description": "Retry the failed automation flow after remediation.",
        "type": "script",
        "script": "scripts/retry_flow.py",
        "safe": True,
    },
    "notify_owner": {
        "name": "Notify Owner",
        "description": "Notify the automation owner about the remediation result.",
        "type": "script",
        "script": "scripts/notify_owner.py",
        "safe": True,
    },
}