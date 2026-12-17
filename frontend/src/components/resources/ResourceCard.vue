<template>
  <Card class="h-full flex flex-column resource-card">
    <template #header>
      <div class="tu-thumb flex align-items-center justify-content-center">
        <i :class="iconForType(resource.extension)" style="font-size: 2rem;"></i>
      </div>
    </template>
    <template #title>
      <RouterLink :to="{ name: 'resource-detail', params: { id: resource.id } }"
                  class="no-underline tu-resource-title">
        {{ resource.title }}
      </RouterLink>
    </template>
    <template #subtitle>
      <div class="flex align-items-center gap-2 text-sm tu-muted">
        <span class="mono">{{ resource.extension || '-' }}</span>
        <span>·</span>
        <span>{{ resourceTypeLabel(resource.resource_type) }}</span>
        <span>·</span>
        <span class="mono">{{ formatSize(resource.size_bytes) }}</span>
      </div>
    </template>
    <template #content>
      <p class="tu-resource-desc m-0">{{ truncate(resource.description, 100) }}</p>
    </template>
    <template #footer>
      <div class="flex align-items-center justify-content-between pt-3 mt-3 border-top-1 surface-border">
        <div class="flex align-items-center gap-2 text-sm tu-muted">
          <i class="pi pi-download"></i>
          <span class="mono">{{ resource.download_count }}</span>
        </div>
        <div class="flex align-items-center gap-2 text-sm tu-muted">
          <i class="pi pi-calendar"></i>
          <span class="mono">{{ formatDate(resource.created_at) }}</span>
        </div>
      </div>
    </template>
  </Card>
</template>

<script setup>
import Card from 'primevue/card'
import { RouterLink } from 'vue-router'
import { formatSize, formatDate, truncate } from '@/utils/format'
import { resourceTypeLabel } from '@/utils/labels'

defineProps({
  resource: { type: Object, required: true },
})

function typeGroup(ext) {
  const e = (ext || '').toLowerCase()
  if (['zip', 'rar', '7z', 'tar', 'gz'].includes(e)) return 'archive'
  if (['pdf', 'doc', 'docx', 'txt'].includes(e)) return 'document'
  if (['mp4', 'mkv', 'avi'].includes(e)) return 'video'
  if (['exe', 'msi', 'bin', 'apk'].includes(e)) return 'software'
  if (['iso', 'img'].includes(e)) return 'disk'
  return 'document'
}

function iconForType(ext) {
  const group = typeGroup(ext)
  return {
    archive: 'pi pi-box',
    document: 'pi pi-file',
    video: 'pi pi-video',
    software: 'pi pi-desktop',
    disk: 'pi pi-disc',
  }[group]
}
</script>
