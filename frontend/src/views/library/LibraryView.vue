<template>
  <div class="tu-container py-4">
    <div class="tu-page-header">
      <h1 class="tu-page-title">Biblioteca</h1>
      <p class="tu-page-subtitle">Explorá todos los recursos compartidos por la comunidad</p>
    </div>

    <div class="library-layout">
      <aside class="library-sidebar" :class="{ 'is-open': mobileCategoriesOpen }">
        <div class="library-sidebar-head">
          <span class="library-sidebar-title">Categorías</span>
          <button
            type="button"
            class="library-category-chevron library-close-categories"
            aria-label="Cerrar categorías"
            @click="mobileCategoriesOpen = false"
          >
            <i class="pi pi-times"></i>
          </button>
        </div>

        <nav aria-label="Categorías de recursos">
          <button
            type="button"
            class="library-all-categories"
            :class="{ 'is-active': !filters.category_id }"
            @click="clearCategory"
          >
            Todas las categorías
          </button>

          <div v-for="cat in categoriesStore.topLevel()" :key="cat.id" class="library-category">
            <div class="library-category-line">
              <button
                type="button"
                class="library-category-chevron"
                :aria-label="`${expanded.has(cat.id) ? 'Plegar' : 'Expandir'} ${cat.name}`"
                @click="toggleCategory(cat.id)"
              >
                <i class="pi" :class="expanded.has(cat.id) ? 'pi-chevron-down' : 'pi-chevron-right'"></i>
              </button>
              <button
                type="button"
                class="library-category-name"
                :class="{ 'is-active': filters.category_id === cat.id && !filters.subcategory_id }"
                @click="selectCategory(cat.id)"
              >
                {{ cat.name }}
              </button>
            </div>

            <div v-if="expanded.has(cat.id)" class="library-subcategories">
              <button
                v-for="sub in categoriesStore.childrenOf(cat.id)"
                :key="sub.id"
                type="button"
                class="library-subcategory"
                :class="{ 'is-active': filters.subcategory_id === sub.id }"
                @click="selectCategory(cat.id, sub.id)"
              >
                {{ sub.name }}
              </button>
            </div>
          </div>
        </nav>
      </aside>

      <div v-if="mobileCategoriesOpen" class="library-backdrop" @click="mobileCategoriesOpen = false"></div>

      <section class="library-content">
        <ResourceFilters
          v-model:search="filters.search"
          v-model:sort="filters.sort"
          :show-upload="auth.isAuthenticated"
          show-categories-button
          @apply="onApply(filters)"
          @open-categories="mobileCategoriesOpen = true"
          @upload="$router.push('/upload')"
        />

        <div class="library-chips" aria-label="Filtrar por extensión">
          <button
            type="button"
            class="library-chip"
            :class="{ 'is-active': !activeExtension }"
            @click="activeExtension = null"
          >
            Todas
          </button>
          <button
            v-for="ext in availableExtensions"
            :key="ext"
            type="button"
            class="library-chip tu-mono"
            :class="{ 'is-active': activeExtension === ext }"
            @click="activeExtension = activeExtension === ext ? null : ext"
          >
            {{ ext }}
          </button>
        </div>

        <div class="library-list-head">
          <strong>{{ store.total }}</strong> recursos en {{ categoryLabel }}
        </div>

        <div v-if="store.loading" class="tu-empty">Cargando…</div>
        <div v-else-if="store.error" class="tu-alert tu-alert--error">
          Error: {{ store.error }}
        </div>
        <div v-else-if="!visibleItems.length" class="tu-empty">
          {{
            activeExtension
              ? `No hay recursos .${activeExtension.toLowerCase()} en esta página.`
              : 'No se encontraron recursos con los filtros aplicados.'
          }}
        </div>
        <div v-else class="library-list">
          <div class="library-list-header" aria-hidden="true">
            <span>Archivo</span>
            <span>Recurso</span>
            <span>Categoría</span>
            <span>Versión</span>
            <span>Tamaño</span>
            <span>Descargas</span>
            <span>Fecha</span>
          </div>

          <div v-for="r in visibleItems" :key="r.id" class="library-row">
            <span class="tu-ext-badge tu-mono">{{ (r.extension || '—').toUpperCase() }}</span>
            <RouterLink
              :to="{ name: 'resource-detail', params: { id: r.id } }"
              class="library-row__title no-underline"
              :title="r.title"
            >
              {{ r.title }}
            </RouterLink>
            <div class="library-row__meta">
              <span class="library-row__category">{{ categoryName(r.subcategory_id || r.category_id) }}</span>
              <span class="library-row__version tu-mono">v{{ r.version || '1.0' }}</span>
              <span class="library-row__size tu-mono">{{ formatSize(r.size_bytes) }}</span>
              <span class="library-row__downloads">{{ r.download_count }}</span>
              <span class="library-row__date tu-mono">{{ formatDate(r.created_at) }}</span>
            </div>
          </div>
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
      </section>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, reactive, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import Paginator from 'primevue/paginator'
import ResourceFilters from '@/components/resources/ResourceFilters.vue'
import { useResourcesStore } from '@/stores/resources'
import { useCategoriesStore } from '@/stores/categories'
import { useAuthStore } from '@/stores/auth'
import { formatSize, formatDate } from '@/utils/format'

const store = useResourcesStore()
const categoriesStore = useCategoriesStore()
const auth = useAuthStore()
const route = useRoute()
const router = useRouter()

const filters = reactive({
  search: route.query.search || '',
  category_id: route.query.category_id ? Number(route.query.category_id) : null,
  subcategory_id: route.query.subcategory_id ? Number(route.query.subcategory_id) : null,
  sort: route.query.sort || '-created_at',
})

const expanded = reactive(new Set())
const mobileCategoriesOpen = ref(false)
const activeExtension = ref(null)

const categoryLabel = computed(() => {
  if (filters.subcategory_id) {
    const parent = categoriesStore.byId(filters.category_id)
    const sub = categoriesStore.byId(filters.subcategory_id)
    return parent ? `${parent.name} / ${sub?.name || ''}` : sub?.name || 'todas las categorías'
  }
  if (filters.category_id) {
    return categoriesStore.byId(filters.category_id)?.name || 'todas las categorías'
  }
  return 'todas las categorías'
})

const availableExtensions = computed(() =>
  [...new Set(store.items.map((r) => (r.extension || '').toUpperCase()).filter(Boolean))].sort((a, b) =>
    a.localeCompare(b),
  ),
)

const visibleItems = computed(() => {
  if (!activeExtension.value) return store.items
  return store.items.filter((r) => (r.extension || '').toUpperCase() === activeExtension.value)
})

function categoryName(id) {
  return id ? categoriesStore.byId(id)?.name || '—' : '—'
}

function toggleCategory(id) {
  if (expanded.has(id)) expanded.delete(id)
  else expanded.add(id)
}

function selectCategory(categoryId, subcategoryId = null) {
  filters.category_id = categoryId
  filters.subcategory_id = subcategoryId
  if (subcategoryId) expanded.add(categoryId)
  activeExtension.value = null
  mobileCategoriesOpen.value = false
  onApply(filters)
}

function clearCategory() {
  filters.category_id = null
  filters.subcategory_id = null
  activeExtension.value = null
  mobileCategoriesOpen.value = false
  onApply(filters)
}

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
  activeExtension.value = null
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
    if (categoryId) expanded.add(Number(categoryId))
    activeExtension.value = null
    load(Number(page) || 1)
  },
  { immediate: true },
)

onMounted(async () => {
  await categoriesStore.fetchCategories()
})
</script>
