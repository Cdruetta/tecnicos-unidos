<template>
  <div>
    <div class="flex align-items-center justify-content-between mb-3">
      <div>
        <h1 class="tu-page-title">Recursos</h1>
        <p class="tu-page-subtitle">Todos los recursos de la plataforma</p>
      </div>
    </div>

    <div class="tu-card tu-table-card">
      <DataTable :value="items" :loading="loading" paginator :rows="20" :totalRecords="total"
                 :lazy="true" :first="first" @page="onPage">
        <Column field="id" header="ID" style="width: 70px" />
        <Column field="title" header="Título" />
        <Column field="resource_type" header="Tipo" style="width: 120px" />
        <Column field="size_bytes" header="Tamaño" style="width: 100px">
          <template #body="{ data }">{{ formatSize(data.size_bytes) }}</template>
        </Column>
        <Column field="status" header="Estado" style="width: 120px">
          <template #body="{ data }">
            <Tag :value="data.status" :severity="statusSeverity(data.status)" />
          </template>
        </Column>
        <Column field="download_count" header="Descargas" style="width: 100px" />
        <Column header="Acciones" style="width: 150px">
          <template #body="{ data }">
            <div class="flex gap-1">
              <Button icon="pi pi-eye" size="small" text @click="$router.push({ name: 'resource-detail', params: { id: data.id } })" />
              <Button icon="pi pi-trash" size="small" text severity="danger" @click="confirmDelete(data)" />
            </div>
          </template>
        </Column>
      </DataTable>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useConfirm } from 'primevue/useconfirm'
import { useToast } from 'primevue/usetoast'
import DataTable from 'primevue/datatable'
import Column from 'primevue/column'
import Button from 'primevue/button'
import Tag from 'primevue/tag'
import { resourcesService } from '@/services/resources.service'
import { formatSize, statusSeverity } from '@/utils/format'

const confirm = useConfirm()
const toast = useToast()

const items = ref([])
const total = ref(0)
const loading = ref(false)
const first = ref(0)

async function load() {
  loading.value = true
  try {
    const data = await resourcesService.list({
      page: Math.floor(first.value / 20) + 1,
      page_size: 20,
      status_filter: '',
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

function confirmDelete(r) {
  confirm.require({
    message: `¿Eliminar "${r.title}"?`,
    header: 'Confirmar',
    icon: 'pi pi-exclamation-triangle',
    acceptLabel: 'Eliminar',
    rejectLabel: 'Cancelar',
    acceptClass: 'p-button-danger',
    accept: async () => {
      try {
        await resourcesService.remove(r.id)
        toast.add({ severity: 'success', summary: 'Recurso eliminado', life: 3000 })
        load()
      } catch (e) {
        toast.add({ severity: 'error', summary: 'Error', detail: 'No se pudo eliminar', life: 3000 })
      }
    },
  })
}

onMounted(load)
</script>
