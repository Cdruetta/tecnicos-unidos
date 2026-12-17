<template>
  <div class="home">
    <section class="hero py-6" style="background: linear-gradient(135deg, #1e40af 0%, #3b82f6 100%);">
      <div class="tu-container text-center text-white">
        <h1 class="mt-0 mb-2" style="font-size: 2.5rem; letter-spacing: 1px;">TÉCNICOS UNIDOS</h1>
        <p class="mt-0 mb-4" style="font-size: 1.125rem; opacity: 0.95;">
          La comunidad profesional para técnicos informáticos
        </p>
        <div class="flex justify-content-center gap-2 flex-wrap">
          <Button label="Explorar biblioteca" icon="pi pi-search" severity="contrast" @click="$router.push('/library')" />
          <Button v-if="!auth.isAuthenticated" label="Crear cuenta" icon="pi pi-user-plus" outlined severity="contrast" @click="$router.push('/register')" />
          <Button v-if="auth.isAuthenticated" label="Subir recurso" icon="pi pi-upload" outlined severity="contrast" @click="$router.push('/upload')" />
        </div>
      </div>
    </section>

    <div class="tu-container py-5">
      <!-- Estadísticas -->
      <div class="grid mb-5">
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

      <!-- Categorías -->
      <div class="mb-5">
        <h2 class="mb-3">Categorías</h2>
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
      </div>

      <!-- Últimos recursos -->
      <div class="mb-5">
        <div class="flex align-items-center justify-content-between mb-3">
          <h2 class="m-0">Últimos recursos</h2>
          <RouterLink to="/library" class="text-sm">Ver todos →</RouterLink>
        </div>
        <div v-if="loadingLatest" class="tu-empty">Cargando…</div>
        <div v-else-if="!latest.length" class="tu-empty">Todavía no hay recursos publicados.</div>
        <div v-else class="grid">
          <div v-for="r in latest" :key="r.id" class="col-12 md:col-6 lg:col-3">
            <ResourceCard :resource="r" />
          </div>
        </div>
      </div>

      <!-- Populares -->
      <div>
        <div class="flex align-items-center justify-content-between mb-3">
          <h2 class="m-0">Más descargados</h2>
          <RouterLink to="/library" class="text-sm">Ver todos →</RouterLink>
        </div>
        <div v-if="loadingPopular" class="tu-empty">Cargando…</div>
        <div v-else-if="!popular.length" class="tu-empty">Todavía no hay descargas.</div>
        <div v-else class="grid">
          <div v-for="r in popular" :key="r.id" class="col-12 md:col-6 lg:col-3">
            <ResourceCard :resource="r" />
          </div>
        </div>
      </div>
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
