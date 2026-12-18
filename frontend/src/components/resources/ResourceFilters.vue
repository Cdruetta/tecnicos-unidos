<template>
  <div class="library-toolbar">
    <Button
      v-if="showCategoriesButton"
      class="library-categories-button"
      icon="pi pi-list"
      label="Categorías"
      severity="secondary"
      outlined
      size="small"
      @click="$emit('open-categories')"
    />

    <div class="library-search">
      <i class="pi pi-search" aria-hidden="true"></i>
      <InputText
        :modelValue="search"
        placeholder="Buscar por título o descripción…"
        aria-label="Buscar recursos"
        @update:modelValue="$emit('update:search', $event)"
        @keyup.enter="$emit('apply')"
      />
    </div>

    <div class="library-sort">
      <Select
        :modelValue="sort"
        :options="sortOptions"
        optionLabel="label"
        optionValue="value"
        aria-label="Ordenar recursos"
        @update:modelValue="$emit('update:sort', $event)"
        @change="$emit('apply')"
      />
    </div>

    <Button
      v-if="showUpload"
      label="Subir"
      icon="pi pi-upload"
      size="small"
      @click="$emit('upload')"
    />
  </div>
</template>

<script setup>
import InputText from 'primevue/inputtext'
import Select from 'primevue/select'
import Button from 'primevue/button'

defineProps({
  search: { type: String, default: '' },
  sort: { type: String, default: '-created_at' },
  showUpload: { type: Boolean, default: false },
  showCategoriesButton: { type: Boolean, default: false },
})

defineEmits(['update:search', 'update:sort', 'apply', 'open-categories', 'upload'])

const sortOptions = [
  { label: 'Más recientes', value: '-created_at' },
  { label: 'Más antiguos', value: 'created_at' },
  { label: 'Más descargados', value: '-download_count' },
  { label: 'Menos descargados', value: 'download_count' },
  { label: 'Título A-Z', value: 'title' },
  { label: 'Título Z-A', value: '-title' },
]
</script>
