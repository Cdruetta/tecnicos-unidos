<template>
  <div class="tu-container py-8 text-center">
    <i class="pi pi-exclamation-circle text-primary" style="font-size: 4rem;"></i>
    <h1 class="mt-3">Página no encontrada</h1>
    <p class="text-color-secondary mb-4">La página que buscás no existe o fue movida.</p>
    <Button label="Volver al inicio" icon="pi pi-home" @click="$router.push('/')" />
  </div>
</template>

<script setup>
import Button from 'primevue/button'
</script>
