import api from './api'

export const adminService = {
  async dashboard() {
    const { data } = await api.get('/statistics/dashboard')
    return data
  },

  async listUsers(params = {}) {
    const { data } = await api.get('/users', { params })
    return data
  },

  async getUser(id) {
    const { data } = await api.get(`/users/${id}`)
    return data
  },

  async createUser(payload) {
    const { data } = await api.post('/users', payload)
    return data
  },

  async updateUser(id, payload) {
    const { data } = await api.patch(`/users/${id}`, payload)
    return data
  },

  async deleteUser(id) {
    const { data } = await api.delete(`/users/${id}`)
    return data
  },

  async activateUser(id) {
    const { data } = await api.post(`/users/${id}/activate`)
    return data
  },

  async deactivateUser(id) {
    const { data } = await api.post(`/users/${id}/deactivate`)
    return data
  },

  async resetUserPassword(id, new_password) {
    const { data } = await api.post(`/users/${id}/reset-password`, { new_password })
    return data
  },

  async listAudit(params = {}) {
    const { data } = await api.get('/admin/audit', { params })
    return data
  },
}

export default adminService
