<template>
  <div class="tu-card">
    <div class="flex align-items-center gap-2 mb-3">
      <i class="pi pi-filter"></i>
      <span class="font-bold">Buscar y filtrar</span>
    </div>
    <div class="grid">
      <div class="col-12 md:col-6 lg:col-4">
        <label class="tu-label" for="filter-search">Buscar</label>
        <InputText
          id="filter-search"
          v-model="local.search"
          placeholder="Título o descripción…"
          class="w-full"
          @keyup.enter="apply"
        />
      </div>

      <div class="col-12 md:col-6 lg:col-2">
        <label class="tu-label" for="filter-category">Categoría</label>
        <Select
          id="filter-category"
          v-model="local.category_id"
          :options="categoriesStore.topLevel()"
          optionLabel="name"
          optionValue="id"
          placeholder="Todas"
          showClear
          class="w-full"
          @change="onCategoryChange"
        />
      </div>

      <div class="col-12 md:col-6 lg:col-2">
        <label class="tu-label" for="filter-subcategory">Subcategoría</label>
        <Select
          id="filter-subcategory"
          v-model="local.subcategory_id"
          :options="subcategories"
          optionLabel="name"
          optionValue="id"
          placeholder="Todas"
          showClear
          class="w-full"
          :disabled="!local.category_id"
        />
      </div>

      <div class="col-12 md:col-6 lg:col-2">
        <label class="tu-label" for="filter-sort">Ordenar</label>
        <Select
          id="filter-sort"
          v-model="local.sort"
          :options="sortOptions"
          optionLabel="label"
          optionValue="value"
          class="w-full"
        />
      </div>

      <div class="col-12 lg:col-2 flex align-items-end gap-2">
        <Button label="Aplicar" icon="pi pi-search" class="flex-1" @click="apply" />
        <Button icon="pi pi-times" severity="secondary" text aria-label="Limpiar filtros" @click="clear" />
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, computed, onMounted } from 'vue'
import InputText from 'primevue/inputtext'
import Select from 'primevue/select'
import Button from 'primevue/button'
import { useCategoriesStore } from '@/stores/categories'

const props = defineProps({
  initial: { type: Object, default: () => ({}) },
})
const emit = defineEmits(['apply'])

const categoriesStore = useCategoriesStore()

const local = reactive({
  search: props.initial.search || '',
  category_id: props.initial.category_id || null,
  subcategory_id: props.initial.subcategory_id || null,
  sort: props.initial.sort || '-created_at',
})

const sortOptions = [
  { label: 'Más recientes', value: '-created_at' },
  { label: 'Más antiguos', value: 'created_at' },
  { label: 'Más descargados', value: '-download_count' },
  { label: 'Menos descargados', value: 'download_count' },
  { label: 'Título A-Z', value: 'title' },
  { label: 'Título Z-A', value: '-title' },
]

const subcategories = computed(() => {
  if (!local.category_id) return []
  return categoriesStore.childrenOf(local.category_id)
})

function onCategoryChange() {
  local.subcategory_id = null
}

function apply() {
  emit('apply', { ...local })
}

function clear() {
  local.search = ''
  local.category_id = null
  local.subcategory_id = null
  local.sort = '-created_at'
  emit('apply', { ...local })
}

onMounted(async () => {
  await categoriesStore.fetchCategories()
})
</script>
