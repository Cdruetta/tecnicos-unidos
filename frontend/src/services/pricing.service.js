import api from './api'

export const pricingService = {
  async list() {
    const { data } = await api.get('/pricing')
    return data
  },

  async adminList() {
    const { data } = await api.get('/admin/pricing')
    return data
  },

  async create(payload) {
    const { data } = await api.post('/admin/pricing', payload)
    return data
  },

  async update(id, payload) {
    const { data } = await api.patch(`/admin/pricing/${id}`, payload)
    return data
  },

  async remove(id) {
    const { data } = await api.delete(`/admin/pricing/${id}`)
    return data
  },

  async adjust(percent, roundTo = 1000) {
    const { data } = await api.post('/admin/pricing/adjust', {
      percent,
      round_to: roundTo,
    })
    return data
  },
}

export default pricingService
