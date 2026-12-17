<template>
  <div class="tu-container py-4">
    <div class="tu-page-header">
      <h1 class="tu-page-title">Mis descargas</h1>
      <p class="tu-page-subtitle">Historial de recursos que descargaste</p>
    </div>

    <div v-if="loading" class="tu-empty">Cargando…</div>
    <div v-else-if="!items.length" class="tu-empty">
      Todavía no descargaste ningún recurso.
    </div>
    <div v-else class="tu-card tu-table-card">
      <DataTable :value="items" paginator :rows="20" :rowsPerPageOptions="[20, 50, 100]">
        <Column field="id" header="ID" style="width: 80px" />
        <Column field="resource_id" header="Recurso" />
        <Column field="downloaded_at" header="Fecha">
          <template #body="{ data }">
            {{ formatDateTime(data.downloaded_at) }}
          </template>
        </Column>
        <Column field="result" header="Resultado" style="width: 120px">
          <template #body="{ data }">
            <Tag :value="data.result" :severity="data.result === 'OK' ? 'success' : 'danger'" />
          </template>
        </Column>
      </DataTable>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useToast } from 'primevue/usetoast'
import DataTable from 'primevue/datatable'
import Column from 'primevue/column'
import Tag from 'primevue/tag'
import { authService } from '@/services/auth.service'
import { formatDateTime } from '@/utils/format'
import { errorMessage } from '@/utils/errors'

const toast = useToast()
const items = ref([])
const loading = ref(true)

onMounted(async () => {
  try {
    const data = await authService.getMyDownloads(1, 100)
    items.value = data.items || []
  } catch (e) {
    toast.add({ severity: 'error', summary: 'Error', detail: errorMessage(e, 'No se pudo cargar el historial.'), life: 3000 })
  } finally {
    loading.value = false
  }
})
</script>
