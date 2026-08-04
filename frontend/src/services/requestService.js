import api from './api'

export const requestService = {
  // Get all blood requests
  getAllRequests: async (page = 1, perPage = 10) => {
    try {
      const params = new URLSearchParams()
      params.append('page', page)
      params.append('per_page', perPage)
      const response = await api.get(`/admin/blood-requests?${params.toString()}`)
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  },

  // Search requests by status
  searchByStatus: async (status, page = 1, perPage = 10) => {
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

  // Get request details
  getRequestDetails: async (requestId) => {
    try {
      const response = await api.get(`/blood-requests/${requestId}`)
      return response.data
    } catch (error) {
      throw error.response?.data || error
    }
  }
}
