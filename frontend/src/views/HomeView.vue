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
      <section class="tu-section">
        <div class="tu-section-header">
          <h2 class="tu-section-title">Explorar recursos</h2>
          <RouterLink to="/library" class="text-sm font-medium">Ver biblioteca</RouterLink>
        </div>

        <div class="home-filters">
          <div class="home-filter-field">
            <label class="tu-label" for="home-category">Categoría</label>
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

          <div class="home-filter-field">
            <label class="tu-label" for="home-latest">Últimos recursos</label>
            <Select
              id="home-latest"
              v-model="selectedLatest"
              :options="latestOptions"
              optionLabel="label"
              optionValue="value"
              :placeholder="loadingLatest ? 'Cargando…' : 'Elegí un recurso'"
              :disabled="loadingLatest || !latestOptions.length"
              aria-label="Últimos recursos"
              @change="goToResource"
            />
          </div>

          <div class="home-filter-field">
            <label class="tu-label" for="home-popular">Más descargados</label>
            <Select
              id="home-popular"
              v-model="selectedPopular"
              :options="popularOptions"
              optionLabel="label"
              optionValue="value"
              :placeholder="loadingPopular ? 'Cargando…' : 'Elegí un recurso'"
              :disabled="loadingPopular || !popularOptions.length"
              aria-label="Más descargados"
              @change="goToResource"
            />
          </div>
        </div>

        <section v-if="auth.isAuthenticated" class="tu-section" style="margin-top: 2rem;">
          <div class="tu-section-header">
            <h2 class="tu-section-title">Tarifas</h2>
          </div>
          <div class="tu-card">
            <p class="tu-muted mb-3">Lista completa de trabajos y mano de obra. Solo visible para administración.</p>
            <RouterLink
              to="/admin/pricing"
              class="tu-button tu-button--secondary tu-button--small w-100"
              style="margin-bottom: 1rem;"
            >
              <i class="pi pi-sync" aria-hidden="true"></i>
              Gestionar tarifas
            </RouterLink>
          </div>
        </section>
      </section>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import Button from 'primevue/button'
import InputText from 'primevue/inputtext'
import Select from 'primevue/select'
import { useAuthStore } from '@/stores/auth'
import { useCategoriesStore } from '@/stores/categories'
import { resourcesService } from '@/services/resources.service'

const auth = useAuthStore()
const categoriesStore = useCategoriesStore()
const router = useRouter()

const searchText = ref('')
const selectedCategory = ref(null)
const selectedLatest = ref(null)
const selectedPopular = ref(null)
const categories = ref([])
const latest = ref([])
const popular = ref([])
const loadingLatest = ref(true)
const loadingPopular = ref(true)

const latestOptions = computed(() => latest.value.map((r) => ({ label: r.title, value: r.id })))
const popularOptions = computed(() => popular.value.map((r) => ({ label: r.title, value: r.id })))

function search() {
  const searchValue = searchText.value.trim()
  router.push({ name: 'library', query: searchValue ? { search: searchValue } : {} })
}

function goToCategory(event) {
  const id = event.value
  router.push({ name: 'library', query: id ? { category_id: id } : {} })
}

function goToResource(event) {
  const id = event.value
  if (id) router.push({ name: 'resource-detail', params: { id } })
}

async function loadLatest() {
  loadingLatest.value = true
  try {
    const data = await resourcesService.list({ page: 1, page_size: 4, sort: '-created_at' })
    latest.value = data.items || []
  } catch (e) {
    // Sin recursos recientes, el desplegable queda vacío.
  } finally {
    loadingLatest.value = false
  }
}

async function loadPopular() {
  loadingPopular.value = true
  try {
    const data = await resourcesService.list({ page: 1, page_size: 4, sort: '-download_count' })
    popular.value = data.items || []
  } catch (e) {
    // Sin recursos populares, el desplegable queda vacío.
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
