<template>
  <div>
    <h1 class="tu-page-title">Estadísticas</h1>
    <p class="tu-page-subtitle">Análisis detallado de la plataforma</p>

    <div v-if="loading" class="tu-empty">Cargando…</div>
    <div v-else-if="error" class="tu-empty" style="color: #991b1b;">{{ error }}</div>
    <template v-else-if="data">
      <div class="grid">
        <div class="col-12 md:col-6 lg:col-3">
          <StatCard label="Total usuarios" :value="data.users.total" icon="pi pi-users" />
        </div>
        <div class="col-12 md:col-6 lg:col-3">
          <StatCard label="Nuevos (7 días)" :value="data.users.new_last_week" icon="pi pi-user-plus"
                    bg-color="#dcfce7" fg-color="#166534" />
        </div>
        <div class="col-12 md:col-6 lg:col-3">
          <StatCard label="Recursos pendientes" :value="data.resources.pending" icon="pi pi-clock"
                    bg-color="#fef3c7" fg-color="#92400e" />
        </div>
        <div class="col-12 md:col-6 lg:col-3">
          <StatCard label="Recursos rechazados" :value="data.resources.rejected" icon="pi pi-times-circle"
                    bg-color="#fee2e2" fg-color="#991b1b" />
        </div>
      </div>

      <div class="grid mt-3">
        <div class="col-12 lg:col-6">
          <div class="tu-card">
            <h3 class="mt-0">Resumen de recursos</h3>
            <div class="flex flex-column gap-2 text-sm">
              <div class="flex justify-content-between">
                <span class="text-color-secondary">Total</span>
                <strong>{{ data.resources.total }}</strong>
              </div>
              <div class="flex justify-content-between">
                <span class="text-color-secondary">Publicados</span>
                <strong>{{ data.resources.published }}</strong>
              </div>
              <div class="flex justify-content-between">
                <span class="text-color-secondary">Pendientes</span>
                <strong>{{ data.resources.pending }}</strong>
              </div>
              <div class="flex justify-content-between">
                <span class="text-color-secondary">Rechazados</span>
                <strong>{{ data.resources.rejected }}</strong>
              </div>
            </div>
          </div>
        </div>

        <div class="col-12 lg:col-6">
          <div class="tu-card">
            <h3 class="mt-0">Uso de almacenamiento</h3>
            <div class="text-center py-3">
              <div class="font-bold text-primary" style="font-size: 2rem;">
                {{ formatSize(data.storage.used_bytes) }}
              </div>
              <div class="text-color-secondary text-sm">Total ocupado por archivos</div>
            </div>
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
import { formatSize } from '@/utils/format'
import { errorMessage } from '@/utils/errors'

const data = ref(null)
const loading = ref(true)
const error = ref('')

onMounted(async () => {
  try {
    data.value = await adminService.dashboard()
  } catch (e) {
    error.value = errorMessage(e, 'No se pudo cargar las estadísticas.')
  } finally {
    loading.value = false
  }
})
</script>
