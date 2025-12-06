import os
import requests
from flask import request, redirect, session, jsonify
# IntegrationItem is project-specific. Replace with your project's IntegrationItem import.
try:
    from integrations.base import IntegrationItem
except Exception:
    class IntegrationItem:
        def __init__(self, id, name, parameters=None):
            self.id = id
            self.name = name
            self.parameters = parameters or {}
        def to_dict(self):
            return {"id": self.id, "name": self.name, "parameters": self.parameters}

HUBSPOT_CLIENT_ID = os.environ.get("HUBSPOT_CLIENT_ID")
HUBSPOT_CLIENT_SECRET = os.environ.get("HUBSPOT_CLIENT_SECRET")
HUBSPOT_REDIRECT_URI = os.environ.get("HUBSPOT_REDIRECT_URI", "http://localhost:3000/api/integrations/hubspot/callback")
SCOPES = "crm.objects.contacts.read crm.objects.companies.read"

def authorize_hubspot():
    """Redirect the user to HubSpot's OAuth authorize URL."""
    if not HUBSPOT_CLIENT_ID:
        return "Missing HUBSPOT_CLIENT_ID environment variable", 500
    auth_url = (
        "https://app.hubspot.com/oauth/authorize"
        f"?client_id={HUBSPOT_CLIENT_ID}"
        f"&redirect_uri={HUBSPOT_REDIRECT_URI}"
        f"&scope={SCOPES}"
        f"&response_type=code"
    )
    return redirect(auth_url)

def oauth2callback_hubspot():
    """Handle HubSpot OAuth callback, exchange code for tokens and store them in session."""
    code = request.args.get("code")
    error = request.args.get("error")
    if error:
        return f"OAuth error: {error}", 400
    if not code:
        return "Missing code parameter", 400

    token_url = "https://api.hubapi.com/oauth/v1/token"
    data = {
        "grant_type": "authorization_code",
        "client_id": HUBSPOT_CLIENT_ID,
        "client_secret": HUBSPOT_CLIENT_SECRET,
        "redirect_uri": HUBSPOT_REDIRECT_URI,
        "code": code,
    }

    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    res = requests.post(token_url, data=data, headers=headers)
    if res.status_code != 200:
        return (f"Token exchange failed: {res.status_code} {res.text}", 400)

    tokens = res.json()
    # tokens contain access_token, refresh_token, expires_in, etc.
    session["hubspot_tokens"] = tokens

    # Redirect back to the frontend (adjust path as needed)
    return redirect("/integrations/success")

def get_hubspot_credentials():
    """Return a list of IntegrationItem-like dicts from HubSpot using the stored access token."""
    tokens = session.get("hubspot_tokens")
    if not tokens or not tokens.get("access_token"):
        return []

    access_token = tokens.get("access_token")
    headers = {"Authorization": f"Bearer {access_token}", "Accept": "application/json"}
    endpoint = "https://api.hubapi.com/crm/v3/objects/contacts?limit=25"

    res = requests.get(endpoint, headers=headers)
    if res.status_code != 200:
        # Try to return a helpful error structure for the frontend/debugging.
        return [{"id": "error", "name": "Error fetching contacts", "parameters": {"status_code": res.status_code, "text": res.text}}]

    data = res.json()
    items = []
    for record in data.get("results", []):
        props = record.get("properties", {})
        name = " ".join(filter(None, [props.get("firstname"), props.get("lastname")])) or props.get("email") or f"Contact {record.get('id')}"
        items.append(
            IntegrationItem(
                id=record.get("id"),
                name=name,
                parameters={
                    "email": props.get("email"),
                    "phone": props.get("phone"),
                },
            ).to_dict() if hasattr(IntegrationItem, 'to_dict') else {
                "id": record.get("id"),
                "name": name,
                "parameters": {"email": props.get("email"), "phone": props.get("phone")},
            }
        )
    return items
