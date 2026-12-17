<template>
  <Card class="tu-interactive h-full flex flex-column resource-card">
    <template #header>
      <div
        class="tu-thumb flex align-items-center justify-content-center"
        :style="{ '--tu-thumb-bg': thumb.bg, color: thumb.color }"
      >
        <i :class="iconForType(resource.extension)" style="font-size: 3rem;"></i>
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
        <i class="pi pi-tag"></i>
        <span>{{ resource.resource_type }}</span>
        <span class="mx-1">·</span>
        <span>{{ formatSize(resource.size_bytes) }}</span>
      </div>
    </template>
    <template #content>
      <p class="tu-resource-desc m-0">{{ truncate(resource.description, 100) }}</p>
    </template>
    <template #footer>
      <div class="flex align-items-center justify-content-between pt-3 mt-3 border-top-1 surface-border">
        <div class="flex align-items-center gap-2 text-sm tu-muted">
          <i class="pi pi-download"></i>
          <span>{{ resource.download_count }}</span>
        </div>
        <div class="flex align-items-center gap-2 text-sm tu-muted">
          <i class="pi pi-calendar"></i>
          <span>{{ formatDate(resource.created_at) }}</span>
        </div>
      </div>
    </template>
  </Card>
</template>

<script setup>
import { computed } from 'vue'
import Card from 'primevue/card'
import { RouterLink } from 'vue-router'
import { formatSize, formatDate, truncate } from '@/utils/format'

const props = defineProps({
  resource: { type: Object, required: true },
})

const THUMBS = {
  archive: { bg: 'linear-gradient(135deg, #ede9fe, #ddd6fe)', color: '#6d28d9' },
  document: { bg: 'linear-gradient(135deg, #dbeafe, #bfdbfe)', color: '#1d4ed8' },
  video: { bg: 'linear-gradient(135deg, #ffe4e6, #fecdd3)', color: '#be123c' },
  software: { bg: 'linear-gradient(135deg, #d1fae5, #a7f3d0)', color: '#047857' },
  disk: { bg: 'linear-gradient(135deg, #fef3c7, #fde68a)', color: '#92400e' },
}

function typeGroup(ext) {
  const e = (ext || '').toLowerCase()
  if (['zip', 'rar', '7z', 'tar', 'gz'].includes(e)) return 'archive'
  if (['pdf', 'doc', 'docx', 'txt'].includes(e)) return 'document'
  if (['mp4', 'mkv', 'avi'].includes(e)) return 'video'
  if (['exe', 'msi', 'bin', 'apk'].includes(e)) return 'software'
  if (['iso', 'img'].includes(e)) return 'disk'
  return 'document'
}

const thumb = computed(() => THUMBS[typeGroup(props.resource.extension)])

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
