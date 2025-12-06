# Example Flask routes to wire the HubSpot integration.
# Add these to your Flask app (adjust imports and blueprint as needed).
from flask import Flask, jsonify
from integrations.hubspot import authorize_hubspot, oauth2callback_hubspot, get_hubspot_credentials

app = Flask(__name__)
app.secret_key = "change-me-for-production"

@app.route('/api/integrations/hubspot/authorize')
def hubspot_authorize_route():
    return authorize_hubspot()

@app.route('/api/integrations/hubspot/callback')
def hubspot_callback_route():
    return oauth2callback_hubspot()

@app.route('/api/integrations/hubspot/items')
def hubspot_items_route():
    items = get_hubspot_credentials()
    return jsonify(items)
