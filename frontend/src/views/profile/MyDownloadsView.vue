<template>
  <div class="tu-container py-4">
    <div class="tu-page-header">
      <h1 class="tu-page-title">Mis descargas</h1>
      <p class="tu-page-subtitle">Historial de recursos que descargaste.</p>
    </div>

    <div v-if="loading" class="tu-empty">Cargando…</div>
    <div v-else-if="!items.length" class="tu-empty">Todavía no descargaste ningún recurso.</div>
    <div v-else class="tu-card tu-table-card">
      <DataTable :value="items" stripedRows responsiveLayout="scroll">
        <Column header="Recurso">
          <template #body="{ data }">
            <RouterLink
              v-if="data.resource_title"
              :to="{ name: 'resource-detail', params: { id: data.resource_id } }"
            >
              {{ data.resource_title }}
            </RouterLink>
            <span v-else class="tu-muted">Recurso no disponible</span>
          </template>
        </Column>
        <Column field="downloaded_at" header="Fecha">
          <template #body="{ data }">{{ formatDateTime(data.downloaded_at) }}</template>
        </Column>
        <Column field="result" header="Resultado">
          <template #body="{ data }">
            <Tag :value="downloadResultLabel(data.result)" :severity="resultSeverity(data.result)" />
          </template>
        </Column>
      </DataTable>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import DataTable from 'primevue/datatable'
import Column from 'primevue/column'
import Tag from 'primevue/tag'
import { api } from '@/services/api'
import { formatDateTime } from '@/utils/format'
import { downloadResultLabel } from '@/utils/labels'

const items = ref([])
const loading = ref(true)

function resultSeverity(r) {
  return r === 'OK' ? 'success' : 'danger'
}

onMounted(async () => {
  try {
    const { data } = await api.get('/profile/downloads', { params: { page_size: 100 } })
    items.value = data.items || []
  } finally {
    loading.value = false
  }
})
</script>
