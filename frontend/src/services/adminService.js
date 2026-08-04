import api from './api'

export const adminService = {
  getDashboard: async () => {
    try {
      const response = await api.get('/admin/dashboard')
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  getAllUsers: async (page = 1, perPage = 10, role = null) => {
    try {
      const params = new URLSearchParams()
      params.append('page', page)
      params.append('per_page', perPage)
      if (role) params.append('role', role)
      const response = await api.get(`/admin/users?${params.toString()}`)
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  getUser: async (userId) => {
    try {
      const response = await api.get(`/admin/users/${userId}`)
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  deleteUser: async (userId) => {
    try {
      const response = await api.delete(`/admin/users/${userId}`)
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  getAllDonors: async (page = 1, perPage = 10, bloodGroup = null, availability = null) => {
    try {
      const params = new URLSearchParams()
      params.append('page', page)
      params.append('per_page', perPage)
      if (bloodGroup) params.append('blood_group', bloodGroup)
      if (availability !== null) params.append('availability', availability)
      const response = await api.get(`/admin/donors?${params.toString()}`)
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  getAllHospitals: async (page = 1, perPage = 10) => {
    try {
      const params = new URLSearchParams()
      params.append('page', page)
      params.append('per_page', perPage)
      const response = await api.get(`/admin/hospitals?${params.toString()}`)
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  getAllRequests: async (page = 1, perPage = 10, status = null) => {
    try {
      const params = new URLSearchParams()
      params.append('page', page)
      params.append('per_page', perPage)
      if (status) params.append('status', status)
      const response = await api.get(`/admin/blood-requests?${params.toString()}`)
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  deleteRequest: async (requestId) => {
    try {
      const response = await api.delete(`/admin/blood-requests/${requestId}`)
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  getInventory: async (hospitalId = null) => {
    try {
      const params = new URLSearchParams()
      if (hospitalId) params.append('hospital_id', hospitalId)
      const response = await api.get(`/admin/inventory?${params.toString()}`)
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  getDonations: async (page = 1, perPage = 10) => {
    try {
      const params = new URLSearchParams()
      params.append('page', page)
      params.append('per_page', perPage)
      const response = await api.get(`/admin/donations?${params.toString()}`)
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  getReports: async () => {
    try {
      const response = await api.get('/admin/reports')
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  }
}
