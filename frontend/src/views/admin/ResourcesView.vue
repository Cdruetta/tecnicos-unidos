<template>
  <div>
    <div class="flex align-items-center justify-content-between mb-3">
      <div>
        <h1 class="tu-page-title">Recursos</h1>
        <p class="tu-page-subtitle">Todos los recursos de la plataforma</p>
      </div>
    </div>

    <div class="tu-card mb-3">
      <div class="grid align-items-end">
        <div class="col-12 md:col-5">
          <label class="tu-label" for="admin-resource-search">Buscar</label>
          <InputText
            id="admin-resource-search"
            v-model="searchText"
            placeholder="Título o descripción…"
            class="w-full"
            @keyup.enter="applyFilters"
          />
        </div>
        <div class="col-12 md:col-3">
          <label class="tu-label" for="admin-resource-status">Estado</label>
          <Select
            id="admin-resource-status"
            v-model="selectedStatus"
            :options="statusOptions"
            optionLabel="label"
            optionValue="value"
            placeholder="Todos"
            showClear
            class="w-full"
            @change="applyFilters"
          />
        </div>
        <div class="col-12 md:col-4 flex gap-2">
          <Button label="Aplicar" icon="pi pi-search" @click="applyFilters" />
          <Button label="Limpiar" icon="pi pi-times" severity="secondary" outlined @click="clearFilters" />
        </div>
      </div>
    </div>

    <div class="tu-card tu-table-card">
      <DataTable :value="items" :loading="loading" paginator :rows="20" :totalRecords="total"
                 :lazy="true" :first="first" @page="onPage">
        <Column field="title" header="Título" />
        <Column field="resource_type" header="Tipo" style="width: 120px">
          <template #body="{ data }">{{ resourceTypeLabel(data.resource_type) }}</template>
        </Column>
        <Column field="size_bytes" header="Tamaño" style="width: 100px">
          <template #body="{ data }">{{ formatSize(data.size_bytes) }}</template>
        </Column>
        <Column field="status" header="Estado" style="width: 150px">
          <template #body="{ data }">
            <Tag :value="statusLabel(data.status)" :severity="statusSeverity(data.status)" />
          </template>
        </Column>
        <Column field="download_count" header="Descargas" style="width: 110px" />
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
import InputText from 'primevue/inputtext'
import Select from 'primevue/select'
import Tag from 'primevue/tag'
import { resourcesService } from '@/services/resources.service'
import { formatSize, statusSeverity } from '@/utils/format'
import { statusLabel, resourceTypeLabel, RESOURCE_STATUSES } from '@/utils/labels'

const confirm = useConfirm()
const toast = useToast()

const items = ref([])
const total = ref(0)
const loading = ref(false)
const first = ref(0)
const searchText = ref('')
const selectedStatus = ref(null)

const statusOptions = RESOURCE_STATUSES.map((value) => ({ label: statusLabel(value), value }))

async function load() {
  loading.value = true
  try {
    const data = await resourcesService.list({
      page: Math.floor(first.value / 20) + 1,
      page_size: 20,
      status_filter: selectedStatus.value || '',
      search: searchText.value.trim() || undefined,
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

function applyFilters() {
  first.value = 0
  load()
}

function clearFilters() {
  searchText.value = ''
  selectedStatus.value = null
  applyFilters()
}

function confirmDelete(r) {
  confirm.require({
    message: `¿Eliminar "${r.title}"?`,
    header: 'Confirmar eliminación',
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
