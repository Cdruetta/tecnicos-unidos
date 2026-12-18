<template>
  <div>
    <h1 class="tu-page-title">Resumen</h1>
    <p class="tu-page-subtitle">Indicadores generales de la plataforma.</p>

    <div v-if="loading" class="tu-empty">Cargando…</div>
    <div v-else-if="error" class="tu-alert tu-alert--error">{{ error }}</div>
    <template v-else-if="data">
      <div class="grid">
        <div class="col-12 md:col-6 lg:col-3">
          <StatCard label="Usuarios" :value="data.users.total" icon="pi pi-users" />
        </div>
        <div class="col-12 md:col-6 lg:col-3">
          <StatCard label="Usuarios activos" :value="data.users.active" icon="pi pi-user-plus" />
        </div>
        <div class="col-12 md:col-6 lg:col-3">
          <StatCard label="Nuevos (7 días)" :value="data.users.new_last_week" icon="pi pi-calendar-plus" />
        </div>
        <div class="col-12 md:col-6 lg:col-3">
          <StatCard label="Recursos publicados" :value="data.resources.published" icon="pi pi-folder-open" />
        </div>
        <div class="col-12 md:col-6 lg:col-3">
          <StatCard label="Recursos pendientes" :value="data.resources.pending" icon="pi pi-clock" />
        </div>
        <div class="col-12 md:col-6 lg:col-3">
          <StatCard label="Recursos rechazados" :value="data.resources.rejected" icon="pi pi-times-circle" />
        </div>
        <div class="col-12 md:col-6 lg:col-3">
          <StatCard label="Descargas totales" :value="data.downloads.total" icon="pi pi-download" />
        </div>
        <div class="col-12 md:col-6 lg:col-3">
          <StatCard label="Almacenamiento usado" :value="formatSize(data.storage.used_bytes)" icon="pi pi-database" />
        </div>
      </div>

      <div class="grid mt-3">
        <div class="col-12 lg:col-6">
          <div class="tu-card">
            <h3 class="mt-0 mb-3">Recursos más descargados</h3>
            <div v-if="!data.top_resources?.length" class="text-color-secondary text-sm">Sin datos.</div>
            <ul v-else class="list-none p-0 m-0">
              <li v-for="(r, i) in data.top_resources" :key="r.id"
                  class="flex align-items-center justify-content-between py-2 border-bottom-1 surface-border gap-3">
                <div class="flex align-items-center gap-2 min-w-0">
                  <span class="font-semibold mono">#{{ i + 1 }}</span>
                  <span class="truncate">{{ r.title }}</span>
                </div>
                <span class="text-color-secondary text-sm mono white-space-nowrap">{{ r.downloads }} descargas</span>
              </li>
            </ul>
          </div>
        </div>

        <div class="col-12 lg:col-6">
          <div class="tu-card">
            <h3 class="mt-0 mb-3">Últimos usuarios registrados</h3>
            <div v-if="!data.latest_users?.length" class="text-color-secondary text-sm">Sin datos.</div>
            <ul v-else class="list-none p-0 m-0">
              <li v-for="u in data.latest_users" :key="u.id"
                  class="flex align-items-center justify-content-between py-2 border-bottom-1 surface-border gap-3">
                <span>{{ u.username }}</span>
                <span class="text-color-secondary text-sm mono">{{ formatDate(u.created_at) }}</span>
              </li>
            </ul>
          </div>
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
    error.value = errorMessage(e, 'No se pudo cargar el resumen.')
  } finally {
    loading.value = false
  }
})
</script>
