<template>
  <div class="tu-container py-4">
    <div v-if="loading" class="tu-empty">Cargando…</div>
    <div v-else-if="error" class="tu-alert tu-alert--error">{{ error }}</div>
    <div v-else-if="resource">
      <div class="mb-3">
        <Button icon="pi pi-arrow-left" label="Volver a la biblioteca" text @click="$router.push('/library')" />
      </div>

      <div class="grid">
        <div class="col-12 lg:col-8">
          <div class="tu-card">
            <div class="flex align-items-start justify-content-between mb-3 gap-3">
              <div>
                <h1 class="mt-0 mb-1">{{ resource.title }}</h1>
                <div class="flex align-items-center gap-2 text-color-secondary text-sm flex-wrap">
                  <span><i class="pi pi-tag mr-1"></i>{{ resourceTypeLabel(resource.resource_type) }}</span>
                  <span>·</span>
                  <span class="mono">v{{ resource.version || '1.0' }}</span>
                  <span>·</span>
                  <span><i class="pi pi-download mr-1"></i><span class="mono">{{ resource.download_count }}</span></span>
                </div>
              </div>
              <Tag v-if="canEdit" :value="statusLabel(resource.status)" :severity="statusSeverity(resource.status)" />
            </div>

            <div class="tu-info-panel p-3 mb-3">
              <div class="flex align-items-center gap-2 mb-2">
                <i class="pi pi-file"></i>
                <strong class="mono">{{ resource.original_filename }}</strong>
              </div>
              <div class="flex flex-wrap gap-3 text-sm text-color-secondary">
                <span><i class="pi pi-tag mr-1"></i><span class="mono">{{ resource.extension?.toUpperCase() || '-' }}</span></span>
                <span><i class="pi pi-database mr-1"></i><span class="mono">{{ formatSize(resource.size_bytes) }}</span></span>
                <span><i class="pi pi-calendar mr-1"></i><span class="mono">{{ formatDateTime(resource.published_at || resource.created_at) }}</span></span>
              </div>
            </div>

            <h3>Descripción</h3>
            <p class="tu-prewrap">{{ resource.description }}</p>

            <div v-if="resource.tags?.length" class="mt-3">
              <h3>Etiquetas</h3>
              <div class="flex flex-wrap gap-2">
                <Chip v-for="t in resource.tags" :key="t" :label="t" />
              </div>
            </div>
          </div>
        </div>

        <div class="col-12 lg:col-4">
          <div class="tu-card">
            <h3 class="mt-0">Descarga</h3>

            <template v-if="resource.status === 'PUBLICADO'">
              <p class="text-color-secondary text-sm">
                Este recurso fue analizado con ClamAV y está publicado.
              </p>
              <Button
                v-if="auth.isAuthenticated"
                label="Descargar"
                icon="pi pi-download"
                class="w-full"
                :loading="downloading"
                @click="handleDownload"
              />
              <Button
                v-else
                label="Ingresá para descargar"
                icon="pi pi-sign-in"
                class="w-full"
                @click="$router.push({ name: 'login', query: { redirect: $route.fullPath } })"
              />
            </template>

            <p v-else class="text-color-secondary text-sm mb-0">
              La descarga va a estar disponible cuando el recurso termine el análisis con ClamAV y quede publicado.
            </p>

            <Divider />
            <h4 class="mt-0 mb-2">Información</h4>
            <div class="text-sm flex flex-column gap-2">
              <div><strong>Tipo:</strong> {{ resourceTypeLabel(resource.resource_type) }}</div>
              <div v-if="resource.category_name"><strong>Categoría:</strong> {{ resource.category_name }}</div>
              <div v-if="resource.author_username"><strong>Autor:</strong> {{ resource.author_username }}</div>
              <div><strong>Versión:</strong> <span class="mono">{{ resource.version || '1.0' }}</span></div>
              <div><strong>Tamaño:</strong> <span class="mono">{{ formatSize(resource.size_bytes) }}</span></div>
              <div v-if="resource.checksum_sha256" class="min-w-0">
                <strong>SHA-256:</strong>
                <div class="mono mt-1" style="overflow-wrap: anywhere;">{{ resource.checksum_sha256 }}</div>
              </div>
            </div>

            <Divider />
            <Button
              v-if="canEdit"
              label="Editar"
              icon="pi pi-pencil"
              severity="secondary"
              outlined
              class="w-full mb-2"
              @click="$router.push({ name: 'resource-edit', params: { id: resource.id } })"
            />
            <Button
              v-if="canEdit"
              label="Eliminar"
              icon="pi pi-trash"
              severity="danger"
              outlined
              class="w-full"
              @click="confirmDelete"
            />
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import Button from 'primevue/button'
import Tag from 'primevue/tag'
import Chip from 'primevue/chip'
import Divider from 'primevue/divider'
import { useConfirm } from 'primevue/useconfirm'
import { useToast } from 'primevue/usetoast'
import { resourcesService } from '@/services/resources.service'
import { useAuthStore } from '@/stores/auth'
import { formatSize, formatDateTime, statusSeverity } from '@/utils/format'
import { statusLabel, resourceTypeLabel } from '@/utils/labels'
import { errorMessage } from '@/utils/errors'

const route = useRoute()
const router = useRouter()
const auth = useAuthStore()
const confirm = useConfirm()
const toast = useToast()

const resource = ref(null)
const loading = ref(true)
const error = ref('')
const downloading = ref(false)

const canEdit = computed(() => {
  if (!resource.value || !auth.user) return false
  return auth.isAdmin || resource.value.user_id === auth.user.id
})

async function load() {
  loading.value = true
  error.value = ''
  try {
    resource.value = await resourcesService.get(route.params.id)
  } catch (e) {
    error.value = errorMessage(e, 'No se pudo cargar el recurso.')
  } finally {
    loading.value = false
  }
}

async function handleDownload() {
  downloading.value = true
  try {
    const url = await resourcesService.downloadUrl(resource.value.id)
    const a = document.createElement('a')
    a.href = url
    a.download = resource.value.original_filename
    document.body.appendChild(a)
    a.click()
    a.remove()
    resource.value.download_count++
    toast.add({ severity: 'success', summary: 'Descarga iniciada', life: 3000 })
  } catch (e) {
    toast.add({ severity: 'error', summary: 'Error', detail: 'No se pudo descargar el archivo.', life: 3000 })
  } finally {
    downloading.value = false
  }
}

function confirmDelete() {
  confirm.require({
    message: `¿Eliminar "${resource.value.title}"?`,
    header: 'Confirmar eliminación',
    icon: 'pi pi-exclamation-triangle',
    acceptLabel: 'Eliminar',
    rejectLabel: 'Cancelar',
    acceptClass: 'p-button-danger',
    accept: async () => {
      try {
        await resourcesService.remove(resource.value.id)
        toast.add({ severity: 'success', summary: 'Recurso eliminado', life: 3000 })
        router.push('/library')
      } catch (e) {
        toast.add({ severity: 'error', summary: 'Error', detail: errorMessage(e, 'No se pudo eliminar.'), life: 3000 })
      }
    },
  })
}

onMounted(load)
</script>
