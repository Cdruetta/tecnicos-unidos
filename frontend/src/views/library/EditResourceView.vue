<template>
  <div class="tu-container py-4">
    <div class="mb-4">
      <h1 class="tu-page-title">Editar recurso</h1>
    </div>

    <div v-if="loading" class="tu-empty">Cargando…</div>
    <div v-else-if="error" class="tu-empty" style="color: #991b1b;">{{ error }}</div>
    <div v-else class="tu-card">
      <form @submit.prevent="handleSubmit" class="flex flex-column gap-3">
        <div>
          <label class="block text-sm font-medium mb-1">Título</label>
          <InputText v-model="form.title" class="w-full" required />
        </div>
        <div>
          <label class="block text-sm font-medium mb-1">Descripción</label>
          <Textarea v-model="form.description" class="w-full" rows="4" required />
        </div>
        <div class="grid">
          <div class="col-12 md:col-6">
            <label class="block text-sm font-medium mb-1">Versión</label>
            <InputText v-model="form.version" class="w-full" />
          </div>
          <div class="col-12 md:col-6">
            <label class="block text-sm font-medium mb-1">Etiquetas (coma)</label>
            <InputText v-model="form.tag_names" class="w-full" />
          </div>
        </div>

        <div v-if="error" class="p-2 border-round text-sm" style="background: #fee2e2; color: #991b1b;">
          {{ error }}
        </div>

        <div class="flex justify-content-end gap-2">
          <Button label="Cancelar" severity="secondary" text @click="$router.back()" />
          <Button type="submit" label="Guardar cambios" icon="pi pi-check" :loading="saving" />
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useToast } from 'primevue/usetoast'
import InputText from 'primevue/inputtext'
import Textarea from 'primevue/textarea'
import Button from 'primevue/button'
import { resourcesService } from '@/services/resources.service'
import { errorMessage } from '@/utils/errors'

const route = useRoute()
const router = useRouter()
const toast = useToast()

const loading = ref(true)
const saving = ref(false)
const error = ref('')

const form = reactive({
  title: '',
  description: '',
  version: '',
  tag_names: '',
})

onMounted(async () => {
  try {
    const r = await resourcesService.get(route.params.id)
    form.title = r.title
    form.description = r.description
    form.version = r.version || ''
    form.tag_names = (r.tags || []).join(', ')
  } catch (e) {
    error.value = errorMessage(e, 'No se pudo cargar el recurso.')
  } finally {
    loading.value = false
  }
})

async function handleSubmit() {
  saving.value = true
  error.value = ''
  try {
    const payload = {
      title: form.title,
      description: form.description,
      version: form.version || null,
      tag_names: form.tag_names.split(',').map((s) => s.trim()).filter(Boolean),
    }
    await resourcesService.update(route.params.id, payload)
    toast.add({ severity: 'success', summary: 'Recurso actualizado', life: 3000 })
    router.push({ name: 'resource-detail', params: { id: route.params.id } })
  } catch (e) {
    error.value = errorMessage(e, 'No se pudo actualizar.')
  } finally {
    saving.value = false
  }
}
</script>
