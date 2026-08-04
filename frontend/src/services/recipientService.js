import api from './api'

export const recipientService = {
  registerAsRecipient: async (bloodGroup, city, state) => {
    try {
      const response = await api.post('/recipient/register', {
        blood_group: bloodGroup,
        city,
        state
      })
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  getProfile: async () => {
    try {
      const response = await api.get('/recipient/profile')
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  updateProfile: async (bloodGroup, city, state) => {
    try {
      const response = await api.put('/recipient/profile', {
        blood_group: bloodGroup,
        city,
        state
      })
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  requestBlood: async (hospitalId, bloodGroup, units, urgency, reason) => {
    try {
      const response = await api.post('/recipient/request-blood', {
        hospital_id: hospitalId,
        blood_group: bloodGroup,
        units,
        urgency,
        reason
      })
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  getRequests: async () => {
    try {
      const response = await api.get('/recipient/requests')
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  getRequestDetails: async (requestId) => {
    try {
      const response = await api.get(`/recipient/request/${requestId}`)
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  cancelRequest: async (requestId) => {
    try {
      const response = await api.delete(`/recipient/request/${requestId}`)
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  }
}
