import api from './api'

export const categoriesService = {
  async list(parentOnly = false) {
    const { data } = await api.get('/categories', { params: { parent_only: parentOnly } })
    return data
  },

  async get(id) {
    const { data } = await api.get(`/categories/${id}`)
    return data
  },

  async create(payload) {
    const { data } = await api.post('/categories', payload)
    return data
  },

  async update(id, payload) {
    const { data } = await api.patch(`/categories/${id}`, payload)
    return data
  },

  async remove(id) {
    const { data } = await api.delete(`/categories/${id}`)
    return data
  },

  async listTags() {
    const { data } = await api.get('/tags')
    return data
  },

  async createTag(name) {
    const { data } = await api.post('/tags', { name })
    return data
  },

  async removeTag(id) {
    const { data } = await api.delete(`/tags/${id}`)
    return data
  },
}

export default categoriesService
