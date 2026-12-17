<template>
  <RouterLink
    :to="{ name: 'resource-detail', params: { id: resource.id } }"
    class="tu-resource-row"
    :aria-label="`Abrir ${resource.title}`"
  >
    <span class="tu-ext-cell">
      <span class="tu-ext-badge mono">{{ resource.extension || '?' }}</span>
    </span>

    <span class="min-w-0">
      <span class="tu-resource-title">{{ resource.title }}</span>
      <span v-if="showDescription && resource.description" class="tu-resource-desc">
        {{ truncate(resource.description, 110) }}
      </span>
    </span>

    <span class="tu-resource-meta" data-label="Categoría">{{ categoryName }}</span>
    <span class="tu-resource-meta mono" data-label="Versión">{{ resource.version || '1.0' }}</span>
    <span class="tu-resource-meta mono" data-label="Tamaño">{{ formatSize(resource.size_bytes) }}</span>
    <span class="tu-resource-meta mono" data-label="Descargas">{{ resource.download_count }}</span>
    <span class="tu-resource-meta mono" data-label="Fecha">{{ formatDate(resource.created_at) }}</span>
  </RouterLink>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import { formatSize, formatDate, truncate } from '@/utils/format'
import { useCategoriesStore } from '@/stores/categories'

const props = defineProps({
  resource: { type: Object, required: true },
  showDescription: { type: Boolean, default: false },
})

const categoriesStore = useCategoriesStore()

const categoryName = computed(() => {
  const category = categoriesStore.byId(props.resource.category_id)
  return category?.name || '—'
})

onMounted(async () => {
  if (!categoriesStore.loaded) {
    try {
      await categoriesStore.fetchCategories()
    } catch (e) {
      // La categoría queda como "-" si no se puede resolver.
    }
  }
})
</script>
