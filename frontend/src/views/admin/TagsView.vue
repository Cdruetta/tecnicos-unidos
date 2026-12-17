<template>
  <div>
    <div class="flex align-items-center justify-content-between mb-3">
      <div>
        <h1 class="tu-page-title">Etiquetas</h1>
        <p class="tu-page-subtitle">{{ tags.length }} etiquetas</p>
      </div>
      <div class="flex gap-2">
        <InputText v-model="newTag" placeholder="Nueva etiqueta" />
        <Button icon="pi pi-plus" label="Crear" @click="create" :loading="saving" />
      </div>
    </div>

    <div class="tu-card tu-table-card">
      <DataTable :value="tags" :loading="loading">
        <Column field="id" header="ID" style="width: 70px" />
        <Column field="name" header="Nombre" />
        <Column field="slug" header="Slug" />
        <Column header="Acciones" style="width: 100px">
          <template #body="{ data }">
            <Button icon="pi pi-trash" size="small" text severity="danger" @click="confirmDelete(data)" />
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
import { categoriesService } from '@/services/categories.service'
import { errorMessage } from '@/utils/errors'

const confirm = useConfirm()
const toast = useToast()

const tags = ref([])
const loading = ref(false)
const saving = ref(false)
const newTag = ref('')

async function load() {
  loading.value = true
  try {
    tags.value = await categoriesService.listTags()
  } finally {
    loading.value = false
  }
}

async function create() {
  const name = newTag.value.trim()
  if (!name) return
  saving.value = true
  try {
    await categoriesService.createTag(name)
    newTag.value = ''
    toast.add({ severity: 'success', summary: 'Etiqueta creada', life: 3000 })
    load()
  } catch (e) {
    toast.add({ severity: 'error', summary: 'Error', detail: errorMessage(e, 'No se pudo crear'), life: 3000 })
  } finally {
    saving.value = false
  }
}

function confirmDelete(t) {
  confirm.require({
    message: `¿Eliminar etiqueta "${t.name}"?`,
    header: 'Confirmar',
    icon: 'pi pi-exclamation-triangle',
    acceptLabel: 'Eliminar',
    rejectLabel: 'Cancelar',
    acceptClass: 'p-button-danger',
    accept: async () => {
      try {
        await categoriesService.removeTag(t.id)
        toast.add({ severity: 'success', summary: 'Etiqueta eliminada', life: 3000 })
        load()
      } catch (e) {
        toast.add({ severity: 'error', summary: 'Error', detail: 'No se pudo eliminar', life: 3000 })
      }
    },
  })
}

onMounted(load)
</script>
