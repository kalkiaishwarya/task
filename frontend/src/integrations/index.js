import AirtableIntegration from './airtable';
import NotionIntegration from './notion';
import HubSpotIntegration from './hubspot';

// Add HubSpotIntegration to the exported list so it's visible in the UI.
export default [
  AirtableIntegration,
  NotionIntegration,
  HubSpotIntegration,
];
