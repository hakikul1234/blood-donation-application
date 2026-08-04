import api from './api'

export const donorService = {
  registerAsDonor: async (bloodGroup, age, gender, weight, city, state) => {
    try {
      const response = await api.post('/donor/register', {
        blood_group: bloodGroup,
        age,
        gender,
        weight,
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
      const response = await api.get('/donor/profile')
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  updateProfile: async (bloodGroup, age, gender, weight, city, state) => {
    try {
      const response = await api.put('/donor/profile', {
        blood_group: bloodGroup,
        age,
        gender,
        weight,
        city,
        state
      })
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  updateAvailability: async (availability) => {
    try {
      const response = await api.put('/donor/availability', {
        availability
      })
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  getDonationHistory: async () => {
    try {
      const response = await api.get('/donor/donation-history')
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  searchDonors: async (bloodGroup, city) => {
    try {
      const params = new URLSearchParams()
      if (bloodGroup) params.append('blood_group', bloodGroup)
      if (city) params.append('city', city)
      const response = await api.get(`/donor/search?${params.toString()}`)
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  getDonor: async (donorId) => {
    try {
      const response = await api.get(`/donor/${donorId}`)
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  }
}
