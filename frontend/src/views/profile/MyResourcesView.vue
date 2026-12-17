<template>
  <div class="tu-container py-4">
    <div class="flex align-items-center justify-content-between mb-4 gap-3 flex-wrap">
      <div>
        <h1 class="tu-page-title">Mis recursos</h1>
        <p class="tu-page-subtitle">Todos los recursos que publicaste.</p>
      </div>
      <Button label="Subir nuevo" icon="pi pi-upload" @click="$router.push('/upload')" />
    </div>

    <div v-if="loading" class="tu-empty">Cargando…</div>
    <div v-else-if="!items.length" class="tu-empty">
      Todavía no publicaste ningún recurso.
      <div class="mt-3">
        <Button label="Subir mi primer recurso" icon="pi pi-upload" @click="$router.push('/upload')" />
      </div>
    </div>
    <div v-else class="grid">
      <div v-for="r in items" :key="r.id" class="col-12 md:col-6 lg:col-4">
        <Card>
          <template #title>
            <RouterLink :to="{ name: 'resource-detail', params: { id: r.id } }"
                        class="no-underline resource-title">
              {{ r.title }}
            </RouterLink>
          </template>
          <template #subtitle>
            <div class="flex align-items-center gap-2 text-sm">
              <Tag :value="statusLabel(r.status)" :severity="statusSeverity(r.status)" />
              <span class="text-color-secondary">{{ resourceTypeLabel(r.resource_type) }}</span>
            </div>
          </template>
          <template #content>
            <div class="flex flex-column gap-2 text-sm text-color-secondary">
              <div><i class="pi pi-download mr-1"></i><span class="mono">{{ r.download_count }}</span> descargas</div>
              <div><i class="pi pi-calendar mr-1"></i><span class="mono">{{ formatDate(r.created_at) }}</span></div>
              <div v-if="r.scan_result && r.status === 'RECHAZADO'" class="tu-alert tu-alert--error">
                <strong>Motivo del rechazo:</strong>
                <div class="mt-1">{{ r.scan_result }}</div>
              </div>
            </div>
          </template>
          <template #footer>
            <div class="flex gap-2">
              <Button icon="pi pi-pencil" label="Editar" size="small" outlined
                      @click="$router.push({ name: 'resource-edit', params: { id: r.id } })" />
              <Button icon="pi pi-trash" label="Eliminar" size="small" severity="danger" outlined
                      @click="confirmDelete(r)" />
            </div>
          </template>
        </Card>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import { useConfirm } from 'primevue/useconfirm'
import { useToast } from 'primevue/usetoast'
import Card from 'primevue/card'
import Button from 'primevue/button'
import Tag from 'primevue/tag'
import { resourcesService } from '@/services/resources.service'
import { useAuthStore } from '@/stores/auth'
import { formatDate, statusSeverity } from '@/utils/format'
import { statusLabel, resourceTypeLabel } from '@/utils/labels'
import { errorMessage } from '@/utils/errors'

const auth = useAuthStore()
const confirm = useConfirm()
const toast = useToast()

const items = ref([])
const loading = ref(true)

async function load() {
  loading.value = true
  try {
    const data = await resourcesService.list({
      user_id: auth.user.id,
      status_filter: '', // todos los estados
      page_size: 100,
    })
    items.value = data.items || []
  } finally {
    loading.value = false
  }
}

function confirmDelete(resource) {
  confirm.require({
    message: `¿Eliminar "${resource.title}"?`,
    header: 'Confirmar',
    icon: 'pi pi-exclamation-triangle',
    acceptLabel: 'Eliminar',
    rejectLabel: 'Cancelar',
    acceptClass: 'p-button-danger',
    accept: async () => {
      try {
        await resourcesService.remove(resource.id)
        items.value = items.value.filter((r) => r.id !== resource.id)
        toast.add({ severity: 'success', summary: 'Recurso eliminado', life: 3000 })
      } catch (e) {
        toast.add({ severity: 'error', summary: 'Error', detail: errorMessage(e, 'No se pudo eliminar.'), life: 3000 })
      }
    },
  })
}

onMounted(load)
</script>
