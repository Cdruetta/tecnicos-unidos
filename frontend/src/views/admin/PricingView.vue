<template>
  <div>
    <div class="flex align-items-center justify-content-between mb-3 gap-2 flex-wrap">
      <div>
        <h1 class="tu-page-title">Tarifas</h1>
        <p class="tu-page-subtitle">
          {{ pricedCount }} precios · {{ items.length - pricedCount }} reglas y notas
        </p>
      </div>
      <div class="flex gap-2 flex-wrap">
        <Button
          label="Ajustar todos (%)"
          icon="pi pi-sync"
          severity="secondary"
          outlined
          @click="openAdjust"
        />
        <Button label="Nueva tarifa" icon="pi pi-plus" @click="openCreate" />
      </div>
    </div>

    <div class="tu-card tu-table-card">
      <DataTable :value="items" :loading="loading">
        <Column field="section" header="Sección" style="min-width: 130px" />
        <Column field="subsection" header="Subsección" style="min-width: 150px">
          <template #body="{ data }">{{ data.subsection || '—' }}</template>
        </Column>
        <Column field="name" header="Servicio" style="min-width: 260px" />
        <Column header="Precio" style="width: 120px">
          <template #body="{ data }">
            <span :class="data.price === null ? 'tu-muted' : 'tu-pricing-price'">
              {{ formatPrice(data.price) }}
            </span>
          </template>
        </Column>
        <Column field="note" header="Nota" style="min-width: 240px">
          <template #body="{ data }">
            <span v-if="data.note" class="tu-pricing-note" title="{{ data.note }}" aria-label="Ver nota"></span>
            <span v-else class="tu-muted" aria-hidden="true">—</span>
          </template>
        </Column>
        <Column header="Activa" style="width: 90px">
          <template #body="{ data }">
            <Tag :value="data.is_active ? 'Sí' : 'No'" :severity="data.is_active ? 'success' : 'secondary'" />
          </template>
        </Column>
        <Column header="Acciones" style="width: 120px">
          <template #body="{ data }">
            <div class="flex gap-1">
              <Button icon="pi pi-pencil" size="small" text @click="openEdit(data)" />
              <Button icon="pi pi-trash" size="small" text severity="danger" @click="confirmDelete(data)" />
            </div>
          </template>
        </Column>
      </DataTable>
    </div>

    <Dialog v-model:visible="dialogVisible" :header="editMode ? 'Editar tarifa' : 'Nueva tarifa'" modal
            :style="{ width: '580px' }">
      <div class="flex flex-column gap-3">
        <div class="grid">
          <div class="col-12 md:col-6">
            <label class="tu-label" for="pricing-section">Sección</label>
            <InputText id="pricing-section" v-model="form.section" class="w-full" />
          </div>
          <div class="col-12 md:col-6">
            <label class="tu-label" for="pricing-subsection">Subsección</label>
            <InputText id="pricing-subsection" v-model="form.subsection" class="w-full"
                       placeholder="Opcional" />
          </div>
        </div>
        <div>
          <label class="tu-label" for="pricing-name">Servicio o regla</label>
          <InputText id="pricing-name" v-model="form.name" class="w-full" />
        </div>
        <div class="grid">
          <div class="col-12 md:col-6">
            <label class="tu-label" for="pricing-price">Precio ($)</label>
            <InputNumber id="pricing-price" v-model="form.price" class="w-full" :min="0"
                         :useGrouping="false" placeholder="Vacío = regla o nota" />
          </div>
          <div class="col-12 md:col-6">
            <label class="tu-label" for="pricing-order">Orden</label>
            <InputNumber id="pricing-order" v-model="form.sort_order" class="w-full" />
          </div>
        </div>
        <div>
          <label class="tu-label" for="pricing-note">Nota</label>
          <Textarea id="pricing-note" v-model="form.note" class="w-full" rows="3" />
        </div>
        <div class="flex align-items-center gap-2">
          <Checkbox v-model="form.is_active" binary inputId="pricing-active" />
          <label for="pricing-active">Visible en la lista pública</label>
        </div>
      </div>
      <template #footer>
        <Button label="Cancelar" text severity="secondary" @click="dialogVisible = false" />
        <Button label="Guardar" icon="pi pi-check" :loading="saving" @click="save" />
      </template>
    </Dialog>

    <Dialog v-model:visible="adjustVisible" header="Ajustar todas las tarifas" modal
            :style="{ width: '480px' }">
      <p class="tu-muted mt-0">
        Aplicá un porcentaje a todos los precios de una sola vez. Las reglas y notas sin
        precio no se modifican.
      </p>
      <div class="grid">
        <div class="col-12 md:col-6">
          <label class="tu-label" for="adjust-percent">Porcentaje (%)</label>
          <InputNumber id="adjust-percent" v-model="adjustForm.percent" class="w-full"
                       :min="-100" :max="1000" suffix=" %" />
          <small class="tu-muted">Ej.: 10 para subir 10%, -5 para bajar 5%.</small>
        </div>
        <div class="col-12 md:col-6">
          <label class="tu-label" for="adjust-round">Redondear a ($)</label>
          <InputNumber id="adjust-round" v-model="adjustForm.roundTo" class="w-full"
                       :min="1" :max="100000" :useGrouping="false" />
        </div>
      </div>
      <div v-if="adjustPreview" class="tu-pricing-note mt-3">
        <i class="pi pi-info-circle" aria-hidden="true"></i>
        <div><span>{{ adjustPreview }}</span></div>
      </div>
      <template #footer>
        <Button label="Cancelar" text severity="secondary" @click="adjustVisible = false" />
        <Button label="Aplicar a todas" icon="pi pi-check" :loading="adjusting" @click="applyAdjust" />
      </template>
    </Dialog>
  </div>
</template>

<script setup>
import { computed, reactive, ref, onMounted } from 'vue'
import { useConfirm } from 'primevue/useconfirm'
import { useToast } from 'primevue/usetoast'
import Button from 'primevue/button'
import DataTable from 'primevue/datatable'
import Column from 'primevue/column'
import Tag from 'primevue/tag'
import Dialog from 'primevue/dialog'
import InputText from 'primevue/inputtext'
import InputNumber from 'primevue/inputnumber'
import Textarea from 'primevue/textarea'
import Checkbox from 'primevue/checkbox'
import { pricingService } from '@/services/pricing.service'
import { formatPrice } from '@/utils/format'
import { errorMessage } from '@/utils/errors'

const confirm = useConfirm()
const toast = useToast()

const items = ref([])
const loading = ref(false)
const saving = ref(false)
const adjusting = ref(false)
const dialogVisible = ref(false)
const adjustVisible = ref(false)
const editMode = ref(false)
const selectedId = ref(null)

const pricedCount = computed(() => items.value.filter((i) => i.price !== null).length)

const groups = computed(() =>
  items.value.reduce((acc, item) => {
    const key = `${item.section}|${item.subsection || ''}`
    if (!acc.length || acc[acc.length - 1].key !== key) {
      acc.push({ key, section: item.section, subsection: item.subsection, items: [] })
    }
    acc[acc.length - 1].items.push(item)
    return acc
  }, [])
)

const sectionFirstFlags = computed(() => {
  const flags = new Array(items.value.length).fill(false)
  const seenSections = new Set()
  for (let i = 0; i < items.value.length; i++) {
    if (!seenSections.has(items.value[i].section)) {
      seenSections.add(items.value[i].section)
      flags[i] = true
    }
  }
  return flags
})

const form = reactive({
  section: 'Otros', subsection: '', name: '', price: null, note: '', sort_order: 0,
  is_active: true,
})

const adjustForm = reactive({ percent: 10, roundTo: 1000 })

const adjustPreview = computed(() => {
  const sample = items.value.find((i) => i.price !== null)
  const percent = Number(adjustForm.percent)
  const step = Number(adjustForm.roundTo)
  if (!sample || !Number.isFinite(percent) || !Number.isFinite(step) || step < 1) return ''
  const value = Math.round((sample.price * (1 + percent / 100)) / step) * step
  return `Ej.: ${formatPrice(sample.price)} → ${formatPrice(Math.max(0, value))}`
})

async function load() {
  loading.value = true
  try {
    items.value = await pricingService.adminList()
  } finally {
    loading.value = false
  }
}

function openCreate() {
  editMode.value = false
  selectedId.value = null
  Object.assign(form, {
    section: 'Otros', subsection: '', name: '', price: null, note: '',
    sort_order: (items.value.length + 1) * 10, is_active: true,
  })
  dialogVisible.value = true
}

function openEdit(item) {
  editMode.value = true
  selectedId.value = item.id
  Object.assign(form, {
    section: item.section, subsection: item.subsection || '', name: item.name,
    price: item.price, note: item.note || '', sort_order: item.sort_order,
    is_active: item.is_active,
  })
  dialogVisible.value = true
}

async function save() {
  saving.value = true
  try {
    const payload = {
      ...form,
      subsection: form.subsection || null,
      note: form.note || null,
    }
    if (editMode.value) {
      await pricingService.update(selectedId.value, payload)
      toast.add({ severity: 'success', summary: 'Tarifa actualizada', life: 3000 })
    } else {
      await pricingService.create(payload)
      toast.add({ severity: 'success', summary: 'Tarifa creada', life: 3000 })
    }
    dialogVisible.value = false
    await load()
  } catch (e) {
    toast.add({ severity: 'error', summary: 'Error', detail: errorMessage(e, 'No se pudo guardar'), life: 3000 })
  } finally {
    saving.value = false
  }
}

function confirmDelete(item) {
  confirm.require({
    message: `¿Eliminar "${item.name}"?`,
    header: 'Confirmar',
    icon: 'pi pi-exclamation-triangle',
    acceptLabel: 'Eliminar',
    rejectLabel: 'Cancelar',
    acceptClass: 'p-button-danger',
    accept: async () => {
      try {
        await pricingService.remove(item.id)
        toast.add({ severity: 'success', summary: 'Tarifa eliminada', life: 3000 })
        await load()
      } catch (e) {
        toast.add({ severity: 'error', summary: 'Error', detail: errorMessage(e, 'No se pudo eliminar'), life: 3000 })
      }
    },
  })
}

function openAdjust() {
  Object.assign(adjustForm, { percent: 10, roundTo: 1000 })
  adjustVisible.value = true
}

async function applyAdjust() {
  if (pricedCount.value === 0) {
    toast.add({ severity: 'warn', summary: 'No hay precios para ajustar', life: 3000 })
    return
  }
  adjusting.value = true
  try {
    const result = await pricingService.adjust(Number(adjustForm.percent), Number(adjustForm.roundTo))
    adjustVisible.value = false
    toast.add({
      severity: 'success',
      summary: `${result.updated} tarifas actualizadas`,
      detail: `Se aplicó ${result.percent > 0 ? '+' : ''}${result.percent}% con redondeo a $${result.round_to}.`,
      life: 4000,
    })
    await load()
  } catch (e) {
    toast.add({ severity: 'error', summary: 'Error', detail: errorMessage(e, 'No se pudo aplicar el ajuste'), life: 3000 })
  } finally {
    adjusting.value = false
  }
}

onMounted(load)
</script>
