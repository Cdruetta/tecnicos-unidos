<template>
  <div class="tu-card stat-card flex align-items-center gap-3">
    <div class="stat-icon flex align-items-center justify-content-center border-round"
         :style="{ background: bgColor, color: fgColor, width: '56px', height: '56px' }">
      <i :class="icon" style="font-size: 1.5rem;"></i>
    </div>
    <div class="flex-1">
      <div class="text-sm text-color-secondary">{{ label }}</div>
      <div class="font-bold" style="font-size: 1.75rem; line-height: 1.1;">{{ value }}</div>
    </div>
  </div>
</template>

<script setup>
defineProps({
  label: { type: String, required: true },
  value: { type: [String, Number], required: true },
  icon: { type: String, default: 'pi pi-chart-line' },
  bgColor: { type: String, default: '#dbeafe' },
  fgColor: { type: String, default: '#1e40af' },
})
</script>
