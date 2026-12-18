<template>
  <div class="tu-container py-4">
    <div class="tu-page-header">
      <h1 class="tu-page-title">Subir recurso</h1>
      <p class="tu-page-subtitle">Compartí un programa, driver, manual o cualquier herramienta útil</p>
    </div>

    <div class="tu-card">
      <form @submit.prevent="handleSubmit" class="flex flex-column gap-3">
        <div class="grid">
          <div class="col-12 md:col-8">
            <label class="tu-label" for="resource-title">Título *</label>
            <InputText id="resource-title" v-model="form.title" class="w-full" required />
          </div>
          <div class="col-12 md:col-4">
            <label class="tu-label" for="resource-version">Versión</label>
            <InputText id="resource-version" v-model="form.version" class="w-full" placeholder="1.0" />
          </div>
        </div>

        <div>
          <label class="tu-label" for="resource-description">Descripción *</label>
          <Textarea id="resource-description" v-model="form.description" class="w-full" rows="4" required />
        </div>

        <div class="grid">
          <div class="col-12 md:col-4">
            <label class="tu-label" for="resource-type">Tipo de recurso *</label>
            <Select
              id="resource-type"
              v-model="form.resource_type"
              :options="resourceTypes"
              placeholder="Seleccioná una opción"
              class="w-full"
              required
            />
          </div>
          <div class="col-12 md:col-4">
            <label class="tu-label" for="resource-category">Categoría *</label>
            <Select
              id="resource-category"
              v-model="form.category_id"
              :options="categoriesStore.topLevel()"
              optionLabel="name"
              optionValue="id"
              placeholder="Seleccioná una opción"
              class="w-full"
              required
              @change="form.subcategory_id = null"
            />
          </div>
          <div class="col-12 md:col-4">
            <label class="tu-label" for="resource-subcategory">Subcategoría</label>
            <Select
              id="resource-subcategory"
              v-model="form.subcategory_id"
              :options="subcategories"
              optionLabel="name"
              optionValue="id"
              placeholder="Opcional"
              showClear
              class="w-full"
              :disabled="!form.category_id"
            />
          </div>
        </div>

        <div>
          <label class="tu-label" for="resource-tags">Etiquetas (separadas por coma)</label>
          <InputText id="resource-tags" v-model="form.tag_names" class="w-full" placeholder="Windows 11, driver, asus" />
        </div>

        <div>
          <label class="tu-label">Archivo *</label>
          <FileUpload
            mode="advanced"
            :auto="false"
            :fileLimit="1"
            :maxFileSize="2147483648"
            :showUploadButton="false"
            :showCancelButton="false"
            chooseLabel="Seleccionar archivo"
            @select="onFileSelect"
            @clear="onFileClear"
            @remove="onFileClear"
          />
          <small class="text-color-secondary">
            Tamaño máximo: 2 GB. Extensiones permitidas: zip, rar, 7z, iso, exe, msi, pdf, mp4, etc.
          </small>
        </div>

        <div v-if="uploadProgress > 0 && uploadProgress < 100" class="mt-2">
          <ProgressBar :value="uploadProgress" />
          <small class="text-color-secondary">{{ uploadProgress }}%</small>
        </div>

        <div v-if="error" class="tu-alert tu-alert--error">
          {{ error }}
        </div>

        <div class="flex justify-content-end gap-2">
          <Button label="Cancelar" severity="secondary" text @click="$router.push('/library')" />
          <Button type="submit" label="Subir recurso" icon="pi pi-upload" :loading="loading" />
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useToast } from 'primevue/usetoast'
import InputText from 'primevue/inputtext'
import Textarea from 'primevue/textarea'
import Select from 'primevue/select'
import FileUpload from 'primevue/fileupload'
import ProgressBar from 'primevue/progressbar'
import Button from 'primevue/button'
import { useCategoriesStore } from '@/stores/categories'
import { useResourcesStore } from '@/stores/resources'
import { errorMessage } from '@/utils/errors'

const router = useRouter()
const toast = useToast()
const categoriesStore = useCategoriesStore()
const resourcesStore = useResourcesStore()

const resourceTypes = ['programa', 'driver', 'manual', 'iso', 'video', 'tutorial', 'script', 'documento', 'otro']

const form = reactive({
  title: '',
  description: '',
  resource_type: '',
  version: '',
  category_id: null,
  subcategory_id: null,
  tag_names: '',
})

const selectedFile = ref(null)
const loading = ref(false)
const error = ref('')
const uploadProgress = ref(0)

const subcategories = computed(() => {
  if (!form.category_id) return []
  return categoriesStore.childrenOf(form.category_id)
})

function onFileSelect(event) {
  selectedFile.value = event.files[0] || null
}

function onFileClear() {
  selectedFile.value = null
}

async function handleSubmit() {
  error.value = ''
  if (!form.title.trim() || !form.description.trim() || !form.resource_type || !form.category_id) {
    error.value = 'Completá los campos obligatorios.'
    return
  }
  if (!selectedFile.value) {
    error.value = 'Seleccioná un archivo.'
    return
  }
  loading.value = true
  uploadProgress.value = 0
  try {
    const fd = new FormData()
    fd.append('file', selectedFile.value)
    fd.append('title', form.title)
    fd.append('description', form.description)
    fd.append('resource_type', form.resource_type)
    fd.append('category_id', form.category_id)
    if (form.subcategory_id) fd.append('subcategory_id', form.subcategory_id)
    if (form.version) fd.append('version', form.version)
    fd.append('tag_names', form.tag_names || '')

    const resource = await resourcesStore.upload(fd, (ev) => {
      if (ev.total) uploadProgress.value = Math.round((ev.loaded * 100) / ev.total)
    })
    toast.add({ severity: 'success', summary: 'Recurso subido', detail: 'El archivo quedó en análisis con ClamAV.', life: 4000 })
    router.push({ name: 'resource-detail', params: { id: resource.id } })
  } catch (e) {
    error.value = errorMessage(e, 'No se pudo subir el recurso.')
  } finally {
    loading.value = false
  }
}

onMounted(async () => {
  await categoriesStore.fetchCategories()
})
</script>
