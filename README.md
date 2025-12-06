# HubSpot Integration Package (Example)

This ZIP contains example files to add a HubSpot OAuth integration to your project.
It includes:
- backend/integrations/hubspot.py (Flask-compatible handler)
- backend/routes_example.py (example Flask routes)
- frontend/src/integrations/hubspot.js (frontend integration module)
- frontend/src/integrations/index.js (updated index to include HubSpot)
- .env.example
- Instructions below.

## Quick setup

1. Copy `backend/integrations/hubspot.py` into your project's `backend/integrations/` folder.
2. Wire the example routes into your Flask app (see `backend/routes_example.py`).
3. Copy the frontend files into `frontend/src/integrations/`. Ensure your frontend `api` utility is configured to talk to your backend.
4. Add the environment variables from `.env.example` to your local `.env`.
5. Create a HubSpot app at https://developers.hubspot.com/ and set the Redirect URI to:
   `http://localhost:3000/api/integrations/hubspot/callback` (or your production URL).
6. Start backend and frontend, click the HubSpot integration in the UI and follow the OAuth flow.

## Notes & Troubleshooting

- The backend code uses Flask's `session`. Make sure Flask sessions are enabled and `app.secret_key` is set.
- The example `IntegrationItem` class is a small compatibility shim. Replace it with your project's actual IntegrationItem implementation.
- For production you should persist HubSpot tokens (access + refresh) in a secure database and implement token refresh logic using the refresh_token grant.
