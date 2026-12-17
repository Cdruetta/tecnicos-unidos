import api from './api'

export const resourcesService = {
  async list(params = {}) {
    const { data } = await api.get('/resources', { params })
    return data
  },

  async get(id) {
    const { data } = await api.get(`/resources/${id}`)
    return data
  },

  async create(formData, onUploadProgress) {
    const { data } = await api.post('/resources', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
      onUploadProgress,
    })
    return data
  },

  async update(id, payload) {
    const { data } = await api.patch(`/resources/${id}`, payload)
    return data
  },

  async remove(id) {
    const { data } = await api.delete(`/resources/${id}`)
    return data
  },

  downloadUrl(id) {
    return `${api.defaults.baseURL}/resources/${id}/download`
  },

  async download(id) {
    const response = await api.get(`/resources/${id}/download`, {
      responseType: 'blob',
    })
    return response
  },
}

export default resourcesService
