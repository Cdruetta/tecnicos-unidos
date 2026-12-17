<template>
  <Card class="resource-card h-full flex flex-column">
    <template #header>
      <div class="resource-thumb flex align-items-center justify-content-center"
           :style="{ background: 'linear-gradient(135deg, #dbeafe 0%, #bfdbfe 100%)' }">
        <i :class="iconForType(resource.extension)" class="text-primary" style="font-size: 3rem;"></i>
      </div>
    </template>
    <template #title>
      <RouterLink :to="{ name: 'resource-detail', params: { id: resource.id } }"
                  class="no-underline resource-title">
        {{ resource.title }}
      </RouterLink>
    </template>
    <template #subtitle>
      <div class="flex align-items-center gap-2 text-sm text-color-secondary">
        <i class="pi pi-tag"></i>
        <span>{{ resource.resource_type }}</span>
        <span class="mx-1">·</span>
        <span>{{ formatSize(resource.size_bytes) }}</span>
      </div>
    </template>
    <template #content>
      <p class="resource-desc text-color-secondary m-0">
        {{ truncate(resource.description, 100) }}
      </p>
    </template>
    <template #footer>
      <div class="flex align-items-center justify-content-between">
        <div class="flex align-items-center gap-2 text-sm text-color-secondary">
          <i class="pi pi-download"></i>
          <span>{{ resource.download_count }}</span>
        </div>
        <div class="flex align-items-center gap-2 text-sm text-color-secondary">
          <i class="pi pi-calendar"></i>
          <span>{{ formatDate(resource.created_at) }}</span>
        </div>
      </div>
    </template>
  </Card>
</template>

<script setup>
import Card from 'primevue/card'
import { RouterLink } from 'vue-router'
import { formatSize, formatDate, truncate } from '@/utils/format'

defineProps({
  resource: { type: Object, required: true },
})

function iconForType(ext) {
  const e = (ext || '').toLowerCase()
  if (['zip', 'rar', '7z', 'tar', 'gz'].includes(e)) return 'pi pi-box'
  if (['pdf', 'doc', 'docx', 'txt'].includes(e)) return 'pi pi-file'
  if (['mp4', 'mkv', 'avi'].includes(e)) return 'pi pi-video'
  if (['exe', 'msi', 'bin', 'apk'].includes(e)) return 'pi pi-desktop'
  if (['iso', 'img'].includes(e)) return 'pi pi-disc'
  return 'pi pi-file'
}
</script>

<style scoped>
.resource-thumb {
  height: 140px;
  border-radius: 6px 6px 0 0;
}
.resource-title {
  color: var(--tu-text);
  font-weight: 600;
  font-size: 1rem;
}
.resource-title:hover {
  color: var(--tu-primary);
  text-decoration: none;
}
.resource-desc {
  font-size: 0.875rem;
  line-height: 1.4;
}
</style>
