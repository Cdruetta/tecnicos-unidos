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
                <tr v-if="item.price !== null" :class="expanded.has(item.id) ? 'expanded-row' : ''">
                  <td>
                    <span>
                      <i
                        class="pi"
                        :class="expanded.has(item.id) ? 'pi-chevron-up' : 'pi-chevron-down'"
                        @click="expanded.has(item.id) ? expanded.delete(item.id) : expanded.add(item.id)"
                        aria-label="Ver más"
                        style="margin-left: 0.5rem; cursor: pointer; font-size: 0.8rem; color: var(--tu-primary)"
                      />
                      {{ item.name }}
                    </span>
                  </td>
                  <td class="tu-pricing-price">{{ formatPrice(item.price) }}</td>
                </tr>
                <tr v-if="expanded.has(item.id)" class="expanded-detail">
                  <td colspan="2">
                    <div class="tu-empty" style="background: var(--tu-surface); border: 1px solid var(--tu-border); border-radius: var(--tu-radius); padding: 0.75rem;">
                      <p v-if="item.note" class="tu-muted" style="margin: 0; font-size: 0.85rem;">{{ item.note }}</p>
                      <p v-else class="tu-muted" style="margin: 0;">Sin descripción adicional</p>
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

const expanded = ref(new Set)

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

<style scoped>
/* Contenedor de la tabla con bordes redondeados y sombra muy leve */
.tu-pricing-container {
  border-radius: var(--tu-radius);
  box-shadow: var(--tu-shadow);
  overflow: hidden;
}

/* Encabezado sticky con fondo gris muy claro, texto mayoúscula más chico, gris oscuro, letter-spacing */
.tu-pricing-table thead th {
  position: sticky;
  top: 0;
  background: var(--tu-surface-50);
  color: var(--tu-text-muted);
  font-size: 0.65rem;
  font-weight: 600;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  padding: 0.5rem 0.75rem;
  border-bottom: 1px solid var(--tu-surface-200);
}

/* Filas con padding vertical compacto, borde inferior sutil y hover */
.tu-pricing-table tbody tr {
  padding: 0.5rem 0.75rem;
  border-bottom: 1px solid var(--tu-surface-200);
}

.tu-pricing-table tbody tr:hover {
  background: var(--tu-surface-muted);
}

/* Zebra striping muy suave: filas pares con fondo casi invisible */
.tu-pricing-table tbody tr:nth-child(2n) {
  background: var(--tu-surface-50);
}

/* Columna Precio: alineada a la derecha, font-variant-numeric tabular-nums, peso medio */
.tu-pricing-table .tu-pricing-price {
  text-align: right;
  font-variant-numeric: tabular-nums;
  font-weight: 500;
  color: var(--tu-text);
}

/* Columna Servicio: ancho máximo razonable, wrap prolijo */
.tu-pricing-table .tu-pricing-service {
  white-space: normal;
  word-wrap: break-word;
  max-width: 350px;
  font-size: 0.85rem;
}

/* Columna Nota: texto secundario en gris y más chico; "—" atenuado cuándo esté vacía */
.tu-pricing-table .tu-pricing-note {
  color: var(--tu-text-muted);
  font-size: 0.7rem;
}

/* Badge "Activa" estilo pill - aunque en vista pública no usamos badge, lo dejamos por si acera */
.tu-badge-pill {
  display: inline-flex;
  align-items: center;
  padding: 0.2rem 0.5rem;
  border-radius: 9999px;
  font-size: 0.65rem;
  font-weight: 600;
}
.tu-badge-pill--success { background: var(--tu-success-soft); color: var(--tu-success); }
.tu-badge-pill--secondary { background: var(--tu-surface-muted); color: var(--tu-text-muted); }

/* Responsive: en pantallas chicas, scroll horizontal dentro del contenedor */
@media (max-width: 768px) {
  .tu-pricing-container {
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
  }
  .tu-pricing-table thead th,
  .tu-pricing-table tbody td {
    min-width: 120px;
  }
}
</style>
