<template>
  <div class="tu-card flex align-items-center gap-3">
    <div class="tu-stat-icon">
      <i :class="icon"></i>
    </div>
    <div class="flex-1 min-w-0">
      <div class="text-sm tu-muted">{{ label }}</div>
      <div class="tu-value mono">{{ value }}</div>
    </div>
  </div>
</template>

<script setup>
defineProps({
  label: { type: String, required: true },
  value: { type: [String, Number], required: true },
  icon: { type: String, default: 'pi pi-chart-line' },
})
</script>
