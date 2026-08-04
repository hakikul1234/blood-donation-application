import api from './api'

export const authService = {
  register: async (name, email, password, phone, address, role) => {
    try {
      const response = await api.post('/auth/register', {
        name,
        email,
        password,
        phone,
        address,
        role
      })
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  login: async (email, password) => {
    try {
      const response = await api.post('/auth/login', { email, password })
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  getProfile: async () => {
    try {
      const response = await api.get('/auth/profile')
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  updateProfile: async (name, phone, address) => {
    try {
      const response = await api.put('/auth/profile', {
        name,
        phone,
        address
      })
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  verifyToken: async () => {
    try {
      const response = await api.get('/auth/verify-token')
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  }
}
