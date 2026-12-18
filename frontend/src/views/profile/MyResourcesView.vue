<template>
  <div class="tu-container py-4">
    <div class="flex align-items-center justify-content-between mb-4 gap-3 flex-wrap">
      <div class="tu-page-header">
        <h1 class="tu-page-title">Mis recursos</h1>
        <p class="tu-page-subtitle">Todos los recursos que publicaste.</p>
      </div>
      <Button label="Subir recurso" icon="pi pi-upload" @click="$router.push('/upload')" />
    </div>

    <div class="library-chips" role="group" aria-label="Filtrar por estado">
      <button
        v-for="chip in statusChips"
        :key="chip.key"
        type="button"
        class="library-chip"
        :class="{ 'is-active': activeStatus === chip.key }"
        :aria-pressed="activeStatus === chip.key"
        :title="`Cantidad en la página actual: ${chip.count}`"
        @click="activeStatus = chip.key"
      >
        {{ chip.label }}
        <span class="library-chip__count">{{ chip.count }}</span>
      </button>
    </div>

    <div v-if="loading" class="tu-empty">Cargando…</div>

    <div v-else-if="!items.length" class="tu-empty">
      Todavía no publicaste ningún recurso.
      <div class="mt-3">
        <Button label="Subir mi primer recurso" icon="pi pi-upload" @click="$router.push('/upload')" />
      </div>
    </div>

    <template v-else>
      <div class="library-list-head">
        <strong>{{ total }}</strong> recursos en {{ activeStatusLabel }}
      </div>

      <div v-if="!visibleItems.length" class="tu-empty">
        No hay recursos con este estado en la página actual.
      </div>

      <template v-else>
        <div class="library-list">
          <div class="library-list-header library-list-header--mine" aria-hidden="true">
            <span>Archivo</span>
            <span>Recurso</span>
            <span>Estado</span>
            <span>Versión</span>
            <span>Tamaño</span>
            <span>Descargas</span>
            <span>Fecha</span>
            <span>Acciones</span>
          </div>

          <ResourceRow
            v-for="r in visibleItems"
            :key="r.id"
            :resource="r"
            variant="compact"
            :show-category="false"
            :show-status="true"
            :show-actions="true"
            mine
          >
            <template #status>
              <span class="library-row__status">
                <Tag :value="statusLabel(r.status)" :severity="statusSeverity(r.status)" />
              </span>
            </template>

            <template #title-extra>
              <span v-if="r.status === 'RECHAZADO' && r.scan_result" class="library-row__reason">
                Motivo del rechazo: {{ r.scan_result }}
              </span>
            </template>

            <template #actions>
              <span class="library-row__actions">
                <Button
                  icon="pi pi-pencil"
                  size="small"
                  text
                  :aria-label="`Editar ${r.title}`"
                  @click="$router.push({ name: 'resource-edit', params: { id: r.id } })"
                />
                <Button
                  icon="pi pi-trash"
                  size="small"
                  outlined
                  severity="danger"
                  :aria-label="`Eliminar ${r.title}`"
                  @click="confirmDelete(r)"
                />
              </span>
            </template>
          </ResourceRow>
        </div>

        <div v-if="pages > 1" class="flex justify-content-center mt-4">
          <Paginator
            :rows="pageSize"
            :totalRecords="total"
            :first="(page - 1) * pageSize"
            @page="onPage"
            template="PrevPageLink PageLinks NextPageLink"
          />
        </div>
      </template>
    </template>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import Button from 'primevue/button'
import Tag from 'primevue/tag'
import Paginator from 'primevue/paginator'
import { useConfirm } from 'primevue/useconfirm'
import { useToast } from 'primevue/usetoast'
import ResourceRow from '@/components/resources/ResourceRow.vue'
import { resourcesService } from '@/services/resources.service'
import { useAuthStore } from '@/stores/auth'
import { statusSeverity } from '@/utils/format'
import { statusLabel } from '@/utils/labels'
import { errorMessage } from '@/utils/errors'

const auth = useAuthStore()
const confirm = useConfirm()
const toast = useToast()

const items = ref([])
const loading = ref(true)
const page = ref(1)
const pageSize = 20
const total = ref(0)
const pages = ref(0)
const activeStatus = ref('ALL')

const STATUS_GROUPS = {
  PUBLICADO: ['PUBLICADO'],
  PENDIENTE: ['PENDIENTE', 'EN_ANALISIS'],
  RECHAZADO: ['RECHAZADO', 'ERROR'],
}

function countIn(group) {
  return items.value.filter((r) => group.includes(r.status)).length
}

const statusChips = computed(() => [
  { key: 'ALL', label: 'Todos', count: items.value.length },
  { key: 'PUBLICADO', label: 'Publicados', count: countIn(STATUS_GROUPS.PUBLICADO) },
  { key: 'PENDIENTE', label: 'Pendientes', count: countIn(STATUS_GROUPS.PENDIENTE) },
  { key: 'RECHAZADO', label: 'Rechazados', count: countIn(STATUS_GROUPS.RECHAZADO) },
])

const activeStatusLabel = computed(() => {
  const label = statusChips.value.find((chip) => chip.key === activeStatus.value)?.label
  return label ? label.toLowerCase() : 'todos los estados'
})

const visibleItems = computed(() => {
  const group = STATUS_GROUPS[activeStatus.value]
  if (!group) return items.value
  return items.value.filter((r) => group.includes(r.status))
})

async function load(targetPage = page.value) {
  loading.value = true
  try {
    const data = await resourcesService.list({
      user_id: auth.user.id,
      status_filter: '', // todos los estados
      page: targetPage,
      page_size: pageSize,
    })
    items.value = data.items || []
    total.value = data.total || 0
    page.value = data.page || targetPage
    pages.value = data.pages || 0
  } finally {
    loading.value = false
  }
}

function onPage(event) {
  activeStatus.value = 'ALL'
  load(event.page + 1)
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
