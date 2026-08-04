import api from './api'

export const hospitalService = {
  registerAsHospital: async (name, licenseNumber, city, state) => {
    try {
      const response = await api.post('/hospital/register', {
        name,
        license_number: licenseNumber,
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
      const response = await api.get('/hospital/profile')
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  updateProfile: async (name, city, state) => {
    try {
      const response = await api.put('/hospital/profile', {
        name,
        city,
        state
      })
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  getInventory: async () => {
    try {
      const response = await api.get('/hospital/inventory')
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  updateInventory: async (bloodGroup, units, operation = 'add') => {
    try {
      const response = await api.put('/hospital/inventory', {
        blood_group: bloodGroup,
        units,
        operation
      })
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  getRequests: async () => {
    try {
      const response = await api.get('/hospital/requests')
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  approveRequest: async (requestId) => {
    try {
      const response = await api.put(`/hospital/request/${requestId}/approve`)
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  rejectRequest: async (requestId) => {
    try {
      const response = await api.put(`/hospital/request/${requestId}/reject`)
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  recordDonation: async (donorId, bloodGroup, units, recipientId = null) => {
    try {
      const response = await api.post('/hospital/donation', {
        donor_id: donorId,
        blood_group: bloodGroup,
        units,
        recipient_id: recipientId
      })
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  getHospital: async (hospitalId) => {
    try {
      const response = await api.get(`/hospital/${hospitalId}`)
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  }
}
