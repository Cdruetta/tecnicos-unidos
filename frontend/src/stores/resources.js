import { defineStore } from 'pinia'
import { ref } from 'vue'
import { resourcesService } from '@/services/resources.service'

export const useResourcesStore = defineStore('resources', () => {
  const items = ref([])
  const total = ref(0)
  const page = ref(1)
  const pageSize = ref(12)
  const pages = ref(0)
  const loading = ref(false)
  const error = ref(null)

  async function fetchList(params = {}) {
    loading.value = true
    error.value = null
    try {
      const data = await resourcesService.list({
        page: params.page ?? page.value,
        page_size: params.page_size ?? pageSize.value,
        ...params,
      })
      items.value = data.items || []
      total.value = data.total || 0
      page.value = data.page || 1
      pages.value = data.pages || 0
      if (data.page_size) pageSize.value = data.page_size
      return data
    } catch (e) {
      error.value = e.response?.data?.detail || e.message
      throw e
    } finally {
      loading.value = false
    }
  }

  async function fetchOne(id) {
    return resourcesService.get(id)
  }

  async function upload(formData, onProgress) {
    return resourcesService.create(formData, onProgress)
  }

  async function update(id, payload) {
    return resourcesService.update(id, payload)
  }

  async function remove(id) {
    await resourcesService.remove(id)
    items.value = items.value.filter((r) => r.id !== id)
  }

  function reset() {
    items.value = []
    total.value = 0
    page.value = 1
    pages.value = 0
    error.value = null
  }

  return {
    items, total, page, pageSize, pages, loading, error,
    fetchList, fetchOne, upload, update, remove, reset,
  }
})
