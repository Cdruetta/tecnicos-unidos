<template>
  <div class="tu-container py-4">
    <div class="tu-page-header">
      <h1 class="tu-page-title">Biblioteca</h1>
      <p class="tu-page-subtitle">Explorá los recursos compartidos por la comunidad.</p>
    </div>

    <ResourceFilters :initial="filters" @apply="onApply" />

    <div class="mt-4">
      <div class="flex align-items-center justify-content-between mb-3 gap-2 flex-wrap">
        <span class="text-color-secondary text-sm">
          <strong>{{ store.total }}</strong> recursos encontrados
        </span>
        <Button v-if="auth.isAuthenticated" label="Subir recurso" icon="pi pi-upload"
                size="small" @click="$router.push('/upload')" />
      </div>

      <div v-if="store.loading" class="tu-empty">Cargando…</div>
      <div v-else-if="store.error" class="tu-alert tu-alert--error">
        Error: {{ store.error }}
      </div>
      <div v-else-if="!store.items.length" class="tu-empty">
        No se encontraron recursos con los filtros aplicados.
      </div>
      <div v-else class="tu-resource-list" role="list" aria-label="Recursos">
        <div class="tu-resource-row tu-resource-row-head" aria-hidden="true">
          <span>Tipo</span>
          <span>Título</span>
          <span>Categoría</span>
          <span>Versión</span>
          <span>Tamaño</span>
          <span>Descargas</span>
          <span>Fecha</span>
        </div>
        <ResourceRow v-for="r in store.items" :key="r.id" :resource="r" />
      </div>

      <div v-if="store.pages > 1" class="flex justify-content-center mt-4">
        <Paginator
          :rows="store.pageSize"
          :totalRecords="store.total"
          :first="(store.page - 1) * store.pageSize"
          @page="onPage"
          template="PrevPageLink PageLinks NextPageLink"
        />
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import Button from 'primevue/button'
import Paginator from 'primevue/paginator'
import ResourceFilters from '@/components/resources/ResourceFilters.vue'
import ResourceRow from '@/components/resources/ResourceRow.vue'
import { useResourcesStore } from '@/stores/resources'
import { useAuthStore } from '@/stores/auth'

const store = useResourcesStore()
const auth = useAuthStore()
const route = useRoute()
const router = useRouter()

const filters = reactive({
  search: route.query.search || '',
  category_id: route.query.category_id ? Number(route.query.category_id) : null,
  subcategory_id: route.query.subcategory_id ? Number(route.query.subcategory_id) : null,
  sort: route.query.sort || '-created_at',
})

function buildQuery(source = filters) {
  const q = {}
  if (source.search) q.search = source.search
  if (source.category_id) q.category_id = source.category_id
  if (source.subcategory_id) q.subcategory_id = source.subcategory_id
  if (source.sort && source.sort !== '-created_at') q.sort = source.sort
  return q
}

async function load(page = 1) {
  await store.fetchList({ ...filters, page })
}

// La URL es la fuente de verdad: filtros y página se sincronizan desde ella.
function onApply(newFilters) {
  const query = buildQuery(newFilters)
  if (JSON.stringify(query) === JSON.stringify(route.query)) load(1)
  else router.replace({ query })
}

function onPage(event) {
  router.replace({ query: { ...route.query, page: String(event.page + 1) } })
}

watch(
  () => [
    route.query.search,
    route.query.category_id,
    route.query.subcategory_id,
    route.query.sort,
    route.query.page,
  ],
  ([search, categoryId, subcategoryId, sort, page]) => {
    filters.search = search || ''
    filters.category_id = categoryId ? Number(categoryId) : null
    filters.subcategory_id = subcategoryId ? Number(subcategoryId) : null
    filters.sort = sort || '-created_at'
    load(Number(page) || 1)
  },
  { immediate: true },
)
</script>
