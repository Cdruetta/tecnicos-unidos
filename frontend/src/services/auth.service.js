import api from './api'

export const authService = {
  async register(payload) {
    const { data } = await api.post('/auth/register', payload)
    return data
  },

  async login(email, password) {
    const { data } = await api.post('/auth/login', { email, password })
    return data
  },

  async logout() {
    try {
      await api.post('/auth/logout')
    } catch (e) {
      // ignorar errores de logout
    }
  },

  async forgotPassword(email) {
    const { data } = await api.post('/auth/forgot-password', { email })
    return data
  },

  async resetPassword(token, new_password) {
    const { data } = await api.post('/auth/reset-password', { token, new_password })
    return data
  },

  async getProfile() {
    const { data } = await api.get('/profile')
    return data
  },

  async updateProfile(payload) {
    const { data } = await api.patch('/profile', payload)
    return data
  },

  async changePassword(current_password, new_password) {
    const { data } = await api.post('/profile/change-password', { current_password, new_password })
    return data
  },

  async getMyDownloads(page = 1, page_size = 20) {
    const { data } = await api.get('/profile/downloads', { params: { page, page_size } })
    return data
  },
}

export default authService
