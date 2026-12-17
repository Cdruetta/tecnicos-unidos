<template>
  <div>
    <div class="flex align-items-center justify-content-between mb-3">
      <div>
        <h1 class="tu-page-title">Categorías</h1>
        <p class="tu-page-subtitle">{{ categories.length }} categorías</p>
      </div>
      <Button label="Crear categoría" icon="pi pi-plus" @click="openCreate" />
    </div>

    <div class="tu-card p-0">
      <DataTable :value="categories" :loading="loading">
        <Column field="id" header="ID" style="width: 70px" />
        <Column field="name" header="Nombre" />
        <Column field="slug" header="Slug" />
        <Column field="parent_id" header="Padre" style="width: 120px">
          <template #body="{ data }">
            {{ data.parent_id ? (categoriesStore.byId(data.parent_id)?.name || data.parent_id) : '—' }}
          </template>
        </Column>
        <Column field="is_active" header="Activa" style="width: 90px">
          <template #body="{ data }">
            <Tag :value="data.is_active ? 'Sí' : 'No'" :severity="data.is_active ? 'success' : 'secondary'" />
          </template>
        </Column>
        <Column header="Acciones" style="width: 150px">
          <template #body="{ data }">
            <div class="flex gap-1">
              <Button icon="pi pi-pencil" size="small" text @click="openEdit(data)" />
              <Button icon="pi pi-trash" size="small" text severity="danger" @click="confirmDelete(data)" />
            </div>
          </template>
        </Column>
      </DataTable>
    </div>

    <Dialog v-model:visible="dialogVisible" :header="editMode ? 'Editar categoría' : 'Crear categoría'" modal :style="{ width: '500px' }">
      <div class="flex flex-column gap-3">
        <div>
          <label class="block text-sm font-medium mb-1">Nombre</label>
          <InputText v-model="form.name" class="w-full" />
        </div>
        <div>
          <label class="block text-sm font-medium mb-1">Descripción</label>
          <Textarea v-model="form.description" class="w-full" rows="2" />
        </div>
        <div class="grid">
          <div class="col-6">
            <label class="block text-sm font-medium mb-1">Padre</label>
            <Select v-model="form.parent_id" :options="parentOptions" optionLabel="name" optionValue="id"
                    placeholder="Ninguno" showClear class="w-full" />
          </div>
          <div class="col-6">
            <label class="block text-sm font-medium mb-1">Orden</label>
            <InputNumber v-model="form.sort_order" class="w-full" />
          </div>
        </div>
        <div class="flex align-items-center gap-2">
          <Checkbox v-model="form.is_active" binary inputId="cat-active" />
          <label for="cat-active">Activa</label>
        </div>
      </div>
      <template #footer>
        <Button label="Cancelar" text severity="secondary" @click="dialogVisible = false" />
        <Button label="Guardar" icon="pi pi-check" :loading="saving" @click="save" />
      </template>
    </Dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useConfirm } from 'primevue/useconfirm'
import { useToast } from 'primevue/usetoast'
import DataTable from 'primevue/datatable'
import Column from 'primevue/column'
import Button from 'primevue/button'
import Tag from 'primevue/tag'
import Dialog from 'primevue/dialog'
import InputText from 'primevue/inputtext'
import Textarea from 'primevue/textarea'
import Select from 'primevue/select'
import InputNumber from 'primevue/inputnumber'
import Checkbox from 'primevue/checkbox'
import { categoriesService } from '@/services/categories.service'
import { useCategoriesStore } from '@/stores/categories'
import { errorMessage } from '@/utils/errors'

const confirm = useConfirm()
const toast = useToast()
const categoriesStore = useCategoriesStore()

const categories = ref([])
const loading = ref(false)
const dialogVisible = ref(false)
const editMode = ref(false)
const saving = ref(false)
const selectedId = ref(null)

const form = reactive({
  name: '', description: '', parent_id: null, sort_order: 0, is_active: true,
})

const parentOptions = computed(() =>
  categories.value.filter((c) => c.id !== selectedId.value)
)

async function load() {
  loading.value = true
  try {
    categories.value = await categoriesService.list()
    await categoriesStore.fetchCategories(true)
  } finally {
    loading.value = false
  }
}

function openCreate() {
  editMode.value = false
  selectedId.value = null
  Object.assign(form, { name: '', description: '', parent_id: null, sort_order: 0, is_active: true })
  dialogVisible.value = true
}

function openEdit(c) {
  editMode.value = true
  selectedId.value = c.id
  Object.assign(form, {
    name: c.name, description: c.description || '',
    parent_id: c.parent_id, sort_order: c.sort_order, is_active: c.is_active,
  })
  dialogVisible.value = true
}

async function save() {
  saving.value = true
  try {
    if (editMode.value) {
      await categoriesService.update(selectedId.value, { ...form })
      toast.add({ severity: 'success', summary: 'Categoría actualizada', life: 3000 })
    } else {
      await categoriesService.create({ ...form })
      toast.add({ severity: 'success', summary: 'Categoría creada', life: 3000 })
    }
    dialogVisible.value = false
    load()
  } catch (e) {
    toast.add({ severity: 'error', summary: 'Error', detail: errorMessage(e, 'No se pudo guardar'), life: 3000 })
  } finally {
    saving.value = false
  }
}

function confirmDelete(c) {
  confirm.require({
    message: `¿Eliminar categoría "${c.name}"?`,
    header: 'Confirmar',
    icon: 'pi pi-exclamation-triangle',
    acceptLabel: 'Eliminar',
    rejectLabel: 'Cancelar',
    acceptClass: 'p-button-danger',
    accept: async () => {
      try {
        await categoriesService.remove(c.id)
        toast.add({ severity: 'success', summary: 'Categoría eliminada', life: 3000 })
        load()
      } catch (e) {
        toast.add({ severity: 'error', summary: 'Error', detail: errorMessage(e, 'No se pudo eliminar'), life: 3000 })
      }
    },
  })
}

onMounted(load)
</script>
