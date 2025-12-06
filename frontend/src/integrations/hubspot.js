import api from '../utils/api';

const HubSpotIntegration = {
  id: 'hubspot',
  name: 'HubSpot',

  authorize() {
    // Navigate browser to backend authorize endpoint which redirects to HubSpot
    window.location.href = '/api/integrations/hubspot/authorize';
  },

  /**
   * Fetch integration items from backend
   * Expected backend endpoint: GET /api/integrations/hubspot/items
   */
  async getItems() {
    try {
      const res = await api.get('/api/integrations/hubspot/items');
      // adapt to your app's expected shape if necessary
      return res.data;
    } catch (err) {
      console.error('Failed to fetch HubSpot items', err);
      return [];
    }
  }
};

export default HubSpotIntegration;
