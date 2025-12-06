from integrations.hubspot import get_items_hubspot
from auth.oauth_hubspot import get_hubspot_credentials

def main():
    creds = get_hubspot_credentials()
    items = get_items_hubspot(creds)
    for i in items:
        print(i)

if __name__ == "__main__":
    main()
