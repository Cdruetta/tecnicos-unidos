<template>
  <div>
    <h1 class="tu-page-title">Dashboard</h1>
    <p class="tu-page-subtitle">Resumen general de la plataforma</p>

    <div v-if="loading" class="tu-empty">Cargando…</div>
    <div v-else-if="error" class="tu-empty" style="color: #991b1b;">{{ error }}</div>
    <template v-else-if="data">
      <div class="grid">
        <div class="col-12 md:col-6 lg:col-3">
          <StatCard label="Usuarios" :value="data.users.total" icon="pi pi-users" />
        </div>
        <div class="col-12 md:col-6 lg:col-3">
          <StatCard label="Usuarios activos" :value="data.users.active" icon="pi pi-user-plus"
                    bg-color="#dcfce7" fg-color="#166534" />
        </div>
        <div class="col-12 md:col-6 lg:col-3">
          <StatCard label="Recursos publicados" :value="data.resources.published" icon="pi pi-folder-open"
                    bg-color="#fef3c7" fg-color="#92400e" />
        </div>
        <div class="col-12 md:col-6 lg:col-3">
          <StatCard label="Descargas totales" :value="data.downloads.total" icon="pi pi-download"
                    bg-color="#e0e7ff" fg-color="#4338ca" />
        </div>
      </div>

      <div class="grid mt-3">
        <div class="col-12 lg:col-6">
          <div class="tu-card">
            <h3 class="mt-0">Recursos más descargados</h3>
            <div v-if="!data.top_resources?.length" class="text-color-secondary text-sm">Sin datos</div>
            <ul v-else class="list-none p-0 m-0">
              <li v-for="(r, i) in data.top_resources" :key="r.id"
                  class="flex align-items-center justify-content-between py-2 border-bottom-1 surface-border">
                <div class="flex align-items-center gap-2">
                  <span class="font-bold text-primary">#{{ i + 1 }}</span>
                  <span>{{ r.title }}</span>
                </div>
                <span class="text-color-secondary text-sm">{{ r.downloads }} descargas</span>
              </li>
            </ul>
          </div>
        </div>

        <div class="col-12 lg:col-6">
          <div class="tu-card">
            <h3 class="mt-0">Últimos usuarios registrados</h3>
            <div v-if="!data.latest_users?.length" class="text-color-secondary text-sm">Sin datos</div>
            <ul v-else class="list-none p-0 m-0">
              <li v-for="u in data.latest_users" :key="u.id"
                  class="flex align-items-center justify-content-between py-2 border-bottom-1 surface-border">
                <span>{{ u.username }}</span>
                <span class="text-color-secondary text-sm">{{ formatDate(u.created_at) }}</span>
              </li>
            </ul>
          </div>
        </div>
      </div>

      <div class="tu-card mt-3">
        <h3 class="mt-0">Almacenamiento</h3>
        <div class="text-sm">
          <strong>Usado:</strong> {{ formatSize(data.storage.used_bytes) }}
        </div>
      </div>
    </template>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import StatCard from '@/components/admin/StatCard.vue'
import { adminService } from '@/services/admin.service'
import { formatSize, formatDate } from '@/utils/format'
import { errorMessage } from '@/utils/errors'

const data = ref(null)
const loading = ref(true)
const error = ref('')

onMounted(async () => {
  try {
    data.value = await adminService.dashboard()
  } catch (e) {
    error.value = errorMessage(e, 'No se pudo cargar el dashboard.')
  } finally {
    loading.value = false
  }
})
</script>
