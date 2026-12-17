<template>
  <div class="tu-container py-8">
    <div class="tu-card tu-narrow text-center py-6">
      <i class="pi pi-exclamation-circle text-primary" style="font-size: 4rem;"></i>
      <h1 class="mt-3 mb-2">Página no encontrada</h1>
      <p class="tu-muted mb-4">La página que buscás no existe o fue movida.</p>
      <Button label="Volver al inicio" icon="pi pi-home" @click="$router.push('/')" />
    </div>
  </div>
</template>

<script setup>
import Button from 'primevue/button'
</script>
