import { defineStore } from 'pinia'
import { ref } from 'vue'
import { categoriesService } from '@/services/categories.service'

export const useCategoriesStore = defineStore('categories', () => {
  const categories = ref([])
  const tags = ref([])
  const loading = ref(false)
  const loaded = ref(false)

  async function fetchCategories(force = false) {
    if (loaded.value && !force) return categories.value
    loading.value = true
    try {
      categories.value = await categoriesService.list()
      loaded.value = true
      return categories.value
    } finally {
      loading.value = false
    }
  }

  async function fetchTags(force = false) {
    if (tags.value.length && !force) return tags.value
    tags.value = await categoriesService.listTags()
    return tags.value
  }

  function topLevel() {
    return categories.value.filter((c) => !c.parent_id)
  }

  function childrenOf(parentId) {
    return categories.value.filter((c) => c.parent_id === parentId)
  }

  function byId(id) {
    return categories.value.find((c) => c.id === id) || null
  }

  return {
    categories, tags, loading, loaded,
    fetchCategories, fetchTags, topLevel, childrenOf, byId,
  }
})
