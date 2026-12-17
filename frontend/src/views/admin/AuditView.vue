<template>
  <div>
    <div>
      <h1 class="tu-page-title">Auditoría</h1>
      <p class="tu-page-subtitle">Registro de acciones de los usuarios</p>
    </div>

    <div class="tu-card tu-table-card">
      <DataTable :value="items" :loading="loading" paginator :rows="50" :totalRecords="total"
                 :lazy="true" :first="first" @page="onPage">
        <Column field="id" header="ID" style="width: 80px" />
        <Column field="created_at" header="Fecha" style="width: 180px">
          <template #body="{ data }">{{ formatDateTime(data.created_at) }}</template>
        </Column>
        <Column field="user_id" header="Usuario" style="width: 100px" />
        <Column field="action" header="Acción" />
        <Column field="entity_type" header="Entidad" style="width: 120px" />
        <Column field="entity_id" header="ID Entidad" style="width: 100px" />
        <Column field="ip_address" header="IP" style="width: 140px" />
      </DataTable>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import DataTable from 'primevue/datatable'
import Column from 'primevue/column'
import { adminService } from '@/services/admin.service'
import { formatDateTime } from '@/utils/format'

const items = ref([])
const total = ref(0)
const loading = ref(false)
const first = ref(0)

async function load() {
  loading.value = true
  try {
    const data = await adminService.listAudit({
      page: Math.floor(first.value / 50) + 1,
      page_size: 50,
    })
    items.value = data.items || []
    total.value = data.total || 0
  } finally {
    loading.value = false
  }
}

function onPage(event) {
  first.value = event.first
  load()
}

onMounted(load)
</script>
