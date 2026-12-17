<template>
  <div class="home">
    <section class="tu-hero">
      <div class="tu-container">
        <span class="tu-hero-badge">Comunidad técnica</span>
        <h1 class="tu-hero-title">TÉCNICOS UNIDOS</h1>
        <p class="tu-hero-subtitle">
          La comunidad profesional donde los técnicos informáticos comparten
          herramientas, drivers y conocimiento.
        </p>
        <div class="flex justify-content-center gap-2 flex-wrap">
          <Button label="Explorar biblioteca" icon="pi pi-search" severity="contrast" @click="$router.push('/library')" />
          <Button v-if="!auth.isAuthenticated" label="Crear cuenta" icon="pi pi-user-plus" outlined severity="contrast" @click="$router.push('/register')" />
          <Button v-if="auth.isAuthenticated" label="Subir recurso" icon="pi pi-upload" outlined severity="contrast" @click="$router.push('/upload')" />
        </div>
      </div>
    </section>

    <div class="tu-container py-5">
      <section class="tu-section">
        <div class="grid">
          <div class="col-12 md:col-4">
            <StatCard label="Usuarios registrados" :value="stats.users" icon="pi pi-users" />
          </div>
          <div class="col-12 md:col-4">
            <StatCard label="Recursos disponibles" :value="stats.resources" icon="pi pi-folder-open"
                      bg-color="#dcfce7" fg-color="#166534" />
          </div>
          <div class="col-12 md:col-4">
            <StatCard label="Descargas totales" :value="stats.downloads" icon="pi pi-download"
                      bg-color="#fef3c7" fg-color="#92400e" />
          </div>
        </div>
      </section>

      <section v-if="categories.length" class="tu-section">
        <div class="tu-section-header">
          <h2 class="tu-section-title">Categorías</h2>
          <RouterLink to="/library" class="text-sm font-medium">Ver biblioteca →</RouterLink>
        </div>
        <div class="flex flex-wrap gap-2">
          <Button
            v-for="cat in categories"
            :key="cat.id"
            :label="cat.name"
            icon="pi pi-tag"
            severity="secondary"
            outlined
            size="small"
            @click="$router.push({ path: '/library', query: { category_id: cat.id } })"
          />
        </div>
      </section>

      <section class="tu-section">
        <div class="tu-section-header">
          <h2 class="tu-section-title">Últimos recursos</h2>
          <RouterLink to="/library" class="text-sm font-medium">Ver todos →</RouterLink>
        </div>
        <div v-if="loadingLatest" class="tu-empty">Cargando…</div>
        <div v-else-if="!latest.length" class="tu-empty">Todavía no hay recursos publicados.</div>
        <div v-else class="grid">
          <div v-for="r in latest" :key="r.id" class="col-12 md:col-6 lg:col-3">
            <ResourceCard :resource="r" />
          </div>
        </div>
      </section>

      <section class="tu-section">
        <div class="tu-section-header">
          <h2 class="tu-section-title">Más descargados</h2>
          <RouterLink to="/library" class="text-sm font-medium">Ver todos →</RouterLink>
        </div>
        <div v-if="loadingPopular" class="tu-empty">Cargando…</div>
        <div v-else-if="!popular.length" class="tu-empty">Todavía no hay descargas.</div>
        <div v-else class="grid">
          <div v-for="r in popular" :key="r.id" class="col-12 md:col-6 lg:col-3">
            <ResourceCard :resource="r" />
          </div>
        </div>
      </section>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import Button from 'primevue/button'
import { useAuthStore } from '@/stores/auth'
import { useCategoriesStore } from '@/stores/categories'
import { resourcesService } from '@/services/resources.service'
import { adminService } from '@/services/admin.service'
import ResourceCard from '@/components/resources/ResourceCard.vue'
import StatCard from '@/components/admin/StatCard.vue'

const auth = useAuthStore()
const categoriesStore = useCategoriesStore()

const stats = ref({ users: '—', resources: '—', downloads: '—' })
const categories = ref([])
const latest = ref([])
const popular = ref([])
const loadingLatest = ref(true)
const loadingPopular = ref(true)

onMounted(async () => {
  try {
    categories.value = await categoriesStore.fetchCategories()
  } catch (e) {
    // ignorar
  }

  try {
    const data = await resourcesService.list({ page: 1, page_size: 8, sort: '-created_at' })
    latest.value = data.items || []
    stats.value.resources = data.total
  } catch (e) {
    // ignorar
  } finally {
    loadingLatest.value = false
  }

  try {
    const data = await resourcesService.list({ page: 1, page_size: 8, sort: '-download_count' })
    popular.value = data.items || []
  } catch (e) {
    // ignorar
  } finally {
    loadingPopular.value = false
  }

  // Las métricas globales sólo están disponibles para administradores.
  if (auth.isAdmin) {
    try {
      const data = await adminService.dashboard()
      stats.value.users = data.users?.total ?? '—'
      stats.value.downloads = data.downloads?.total ?? '—'
    } catch (e) {
      // se mantienen los valores por defecto
    }
  }
})
</script>
