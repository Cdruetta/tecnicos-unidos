<template>
  <RouterLink
    v-if="variant === 'default'"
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

    <span v-if="showCategory" class="tu-resource-meta" data-label="Categoría">{{ categoryName }}</span>
    <span v-if="showVersion" class="tu-resource-meta mono" data-label="Versión">{{ resource.version || '1.0' }}</span>
    <span v-if="showSize" class="tu-resource-meta mono" data-label="Tamaño">{{ formatSize(resource.size_bytes) }}</span>
    <span v-if="showDownloads" class="tu-resource-meta mono" data-label="Descargas">{{ resource.download_count }}</span>
    <span v-if="showDate" class="tu-resource-meta mono" data-label="Fecha">{{ formatDate(resource.created_at) }}</span>
  </RouterLink>

  <div
    v-else
    class="library-row"
    :class="{ 'library-row--mine': mine }"
    :style="{ '--tu-row-cols': rowColumns }"
  >
    <span class="tu-ext-badge tu-mono">{{ (resource.extension || '—').toUpperCase() }}</span>

    <div class="library-row__title-cell">
      <RouterLink
        :to="{ name: 'resource-detail', params: { id: resource.id } }"
        class="library-row__title no-underline"
        :title="resource.title"
      >
        {{ resource.title }}
      </RouterLink>
      <span v-if="showDescription && resource.description" class="tu-resource-desc">
        {{ truncate(resource.description, 110) }}
      </span>
      <slot name="title-extra" />
    </div>

    <slot name="status" />

    <span v-if="showCategory" class="library-row__category library-row__meta-cell">{{ categoryName }}</span>
    <span v-if="showVersion" class="library-row__version tu-mono library-row__meta-cell">v{{ resource.version || '1.0' }}</span>
    <span v-if="showSize" class="library-row__size tu-mono library-row__meta-cell">{{ formatSize(resource.size_bytes) }}</span>
    <span v-if="showDownloads" class="library-row__downloads library-row__meta-cell">{{ resource.download_count }}</span>
    <span v-if="showDate" class="library-row__date tu-mono library-row__meta-cell">{{ formatDate(resource.created_at) }}</span>

    <slot name="actions" />
  </div>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import { formatSize, formatDate, truncate } from '@/utils/format'
import { useCategoriesStore } from '@/stores/categories'

const props = defineProps({
  resource: { type: Object, required: true },
  categoryId: { type: [Number, String], default: null },
  variant: { type: String, default: 'default' },
  showDescription: { type: Boolean, default: false },
  showCategory: { type: Boolean, default: true },
  showVersion: { type: Boolean, default: true },
  showSize: { type: Boolean, default: true },
  showDownloads: { type: Boolean, default: true },
  showDate: { type: Boolean, default: true },
  showStatus: { type: Boolean, default: false },
  showActions: { type: Boolean, default: false },
  mine: { type: Boolean, default: false },
})

const categoriesStore = useCategoriesStore()

const categoryName = computed(() => {
  const id = props.categoryId ?? props.resource.category_id
  const category = categoriesStore.byId(id)
  return category?.name || '—'
})

/** Ancho de columnas de la fila compacta, según las celdas que pide la vista. */
const rowColumns = computed(() => {
  const cols = ['64px', 'minmax(0, 1fr)']
  if (props.showStatus) cols.push('122px')
  if (props.showCategory) cols.push('150px')
  cols.push('76px', '84px', '84px', '104px')
  if (props.showActions) cols.push('88px')
  return cols.join(' ')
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
