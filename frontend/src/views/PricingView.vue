<template>
  <div class="tu-container py-4">
    <div class="tu-page-header">
      <h1 class="tu-page-title">Tarifas de trabajos</h1>
      <p class="tu-page-subtitle">{{ intro }}</p>
    </div>

    <div v-if="loading" class="tu-empty">Cargando tarifas…</div>
    <div v-else-if="error" class="tu-empty">
      No se pudieron cargar las tarifas. Intentá recargar la página.
    </div>
    <div v-else-if="!groups.length" class="tu-empty">
      Todavía no hay tarifas publicadas.
    </div>

    <section v-for="group in groups" :key="group.key" class="tu-section">
      <div class="tu-pricing-group-head">
        <h2 v-if="group.showSection" class="tu-section-title">{{ group.section }}</h2>
        <h3 v-if="group.subsection" class="tu-pricing-subsection">{{ group.subsection }}</h3>
      </div>

      <div class="tu-card tu-table-card">
        <div class="tu-pricing-tablewrap">
          <table class="tu-pricing-table">
            <thead>
              <tr>
                <th scope="col">Servicio</th>
                <th scope="col" class="tu-pricing-price">Precio</th>
              </tr>
            </thead>
            <tbody>
              <template v-for="item in group.items" :key="item.id">
                <tr v-if="item.price !== null">
                  <td>
                    <span>{{ item.name }}</span>
                    <template v-if="item.note">
                      <i class="pi pi-info-circle tu-pricing-note" title="{{ item.note }}" aria-label="Ver nota"></i>
                    </template>
                    <template v-else>
                      <span class="tu-muted" aria-hidden="true">—</span>
                    </template>
                  </td>
                  <td class="tu-pricing-price">{{ formatPrice(item.price) }}</td>
                </tr>
                <tr v-else class="tu-pricing-rule-row">
                  <td colspan="2">
                    <div class="tu-pricing-note">
                      <i class="pi pi-info-circle" aria-hidden="true"></i>
                      <div>
                        <strong>{{ item.name }}</strong>
                        <span v-if="item.note">{{ item.note }}</span>
                      </div>
                    </div>
                  </td>
                </tr>
              </template>
            </tbody>
          </table>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { pricingService } from '@/services/pricing.service'
import { formatPrice } from '@/utils/format'

const items = ref([])
const loading = ref(true)
const error = ref(false)

const intro = computed(
  () => items.value.find((i) => i.section === 'General' && i.name === 'Vigencia')?.note
    || 'Valores de mano de obra. No incluyen IVA.',
)

const groups = computed(() => {
  const result = []
  const seenSections = new Set()

  for (const item of items.value) {
    if (item.section === 'General') continue

    const last = result[result.length - 1]
    let group = last && last.section === item.section && last.subsection === item.subsection
      ? last
      : null

    if (!group) {
      group = {
        key: `${item.section}|${item.subsection || ''}`,
        section: item.section,
        subsection: item.subsection,
        showSection: !seenSections.has(item.section),
        items: [],
      }
      seenSections.add(item.section)
      result.push(group)
    }
    group.items.push(item)
  }
  return result
})

onMounted(async () => {
  try {
    items.value = await pricingService.list()
  } catch (e) {
    error.value = true
  } finally {
    loading.value = false
  }
})
</script>
