<template>
  <div class="home">
    <section class="tu-hero">
      <div class="tu-container">
        <p class="tu-hero-kicker">Biblioteca técnica comunitaria</p>
        <h1 class="tu-hero-title">TÉCNICOS UNIDOS</h1>
        <p class="tu-hero-subtitle">
          Drivers, programas, ISOs y manuales compartidos por técnicos informáticos.
        </p>

        <form class="tu-hero-search" @submit.prevent="search">
          <label class="tu-label" for="home-search">Buscar en la biblioteca</label>
          <div class="tu-hero-search-row">
            <InputText
              id="home-search"
              v-model="searchText"
              placeholder="Título o descripción…"
              class="w-full"
            />
            <Button type="submit" label="Buscar" icon="pi pi-search" />
          </div>
        </form>

        <div class="tu-hero-actions">
          <RouterLink to="/library" class="text-sm font-medium">Ver biblioteca completa</RouterLink>
          <RouterLink v-if="auth.isAuthenticated" to="/upload" class="text-sm font-medium">Subir recurso</RouterLink>
          <RouterLink v-else to="/register" class="text-sm font-medium">Crear cuenta</RouterLink>
        </div>
      </div>
    </section>

    <div class="tu-container py-4">
      <section v-if="categories.length" class="tu-section">
        <div class="tu-section-header">
          <h2 class="tu-section-title">Categorías</h2>
          <RouterLink to="/library" class="text-sm font-medium">Ver biblioteca</RouterLink>
        </div>
        <div class="home-category-select">
          <label class="tu-label" for="home-category">Explorar por categoría</label>
          <Select
            id="home-category"
            v-model="selectedCategory"
            :options="categories"
            optionLabel="name"
            optionValue="id"
            placeholder="Todas las categorías"
            showClear
            aria-label="Filtrar por categoría"
            @change="goToCategory"
          />
        </div>
      </section>

      <section class="tu-section">
        <div class="tu-section-header">
          <h2 class="tu-section-title">Últimos recursos</h2>
          <div class="flex align-items-center gap-2 flex-wrap">
            <Select
              v-model="latestSort"
              :options="latestSortOptions"
              optionLabel="label"
              optionValue="value"
              aria-label="Ordenar últimos recursos"
              class="home-section-select"
              @change="loadLatest"
            />
            <RouterLink
              :to="{ path: '/library', query: latestSort === '-created_at' ? {} : { sort: latestSort } }"
              class="text-sm font-medium"
            >
              Ver todos
            </RouterLink>
          </div>
        </div>
        <div v-if="loadingLatest" class="tu-empty">Cargando…</div>
        <div v-else-if="!latest.length" class="tu-empty">Todavía no hay recursos publicados.</div>
        <div v-else class="tu-resource-list" role="list" aria-label="Últimos recursos">
          <div class="tu-resource-row tu-resource-row-head" aria-hidden="true">
            <span>Tipo</span>
            <span>Título</span>
            <span>Categoría</span>
            <span>Versión</span>
            <span>Tamaño</span>
            <span>Descargas</span>
            <span>Fecha</span>
          </div>
          <ResourceRow v-for="r in latest" :key="r.id" :resource="r" />
        </div>
      </section>

      <section class="tu-section">
        <div class="tu-section-header">
          <h2 class="tu-section-title">Más descargados</h2>
          <div class="flex align-items-center gap-2 flex-wrap">
            <Select
              v-model="popularSort"
              :options="popularSortOptions"
              optionLabel="label"
              optionValue="value"
              aria-label="Ordenar más descargados"
              class="home-section-select"
              @change="loadPopular"
            />
            <RouterLink
              :to="{ path: '/library', query: { sort: popularSort } }"
              class="text-sm font-medium"
            >
              Ver todos
            </RouterLink>
          </div>
        </div>
        <div v-if="loadingPopular" class="tu-empty">Cargando…</div>
        <div v-else-if="!popular.length" class="tu-empty">Todavía no hay descargas.</div>
        <div v-else class="tu-resource-list" role="list" aria-label="Más descargados">
          <div class="tu-resource-row tu-resource-row-head" aria-hidden="true">
            <span>Tipo</span>
            <span>Título</span>
            <span>Categoría</span>
            <span>Versión</span>
            <span>Tamaño</span>
            <span>Descargas</span>
            <span>Fecha</span>
          </div>
          <ResourceRow v-for="r in popular" :key="r.id" :resource="r" />
        </div>
      </section>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import Button from 'primevue/button'
import InputText from 'primevue/inputtext'
import Select from 'primevue/select'
import { useAuthStore } from '@/stores/auth'
import { useCategoriesStore } from '@/stores/categories'
import { resourcesService } from '@/services/resources.service'
import ResourceRow from '@/components/resources/ResourceRow.vue'

const auth = useAuthStore()
const categoriesStore = useCategoriesStore()
const router = useRouter()

const searchText = ref('')
const selectedCategory = ref(null)
const categories = ref([])
const latest = ref([])
const popular = ref([])
const loadingLatest = ref(true)
const loadingPopular = ref(true)
const latestSort = ref('-created_at')
const popularSort = ref('-download_count')

const latestSortOptions = [
  { label: 'Más recientes', value: '-created_at' },
  { label: 'Más antiguos', value: 'created_at' },
  { label: 'Título A-Z', value: 'title' },
  { label: 'Título Z-A', value: '-title' },
]

const popularSortOptions = [
  { label: 'Más descargados', value: '-download_count' },
  { label: 'Menos descargados', value: 'download_count' },
  { label: 'Más recientes', value: '-created_at' },
]

function search() {
  const searchValue = searchText.value.trim()
  router.push({ name: 'library', query: searchValue ? { search: searchValue } : {} })
}

function goToCategory(event) {
  const id = event.value
  router.push({ name: 'library', query: id ? { category_id: id } : {} })
}

async function loadLatest() {
  loadingLatest.value = true
  try {
    const data = await resourcesService.list({ page: 1, page_size: 4, sort: latestSort.value })
    latest.value = data.items || []
  } catch (e) {
    // Sin recursos recientes se muestra el estado vacío.
  } finally {
    loadingLatest.value = false
  }
}

async function loadPopular() {
  loadingPopular.value = true
  try {
    const data = await resourcesService.list({ page: 1, page_size: 4, sort: popularSort.value })
    popular.value = data.items || []
  } catch (e) {
    // Sin recursos populares se muestra el estado vacío.
  } finally {
    loadingPopular.value = false
  }
}

onMounted(async () => {
  try {
    categories.value = await categoriesStore.fetchCategories()
  } catch (e) {
    // El listado de categorías es opcional en la portada.
  }

  await Promise.all([loadLatest(), loadPopular()])
})
</script>
