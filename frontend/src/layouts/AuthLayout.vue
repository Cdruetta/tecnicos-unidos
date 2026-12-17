<template>
  <div class="layout-auth min-h-screen flex align-items-center justify-content-center p-3"
       style="background: linear-gradient(135deg, #1e40af 0%, #3b82f6 100%);">
    <div class="w-full" style="max-width: 440px;">
      <div class="text-center mb-4">
        <RouterLink to="/" class="no-underline">
          <h1 class="text-white m-0" style="font-size: 2rem; letter-spacing: 1px;">TÉCNICOS UNIDOS</h1>
          <p class="text-white mt-1 mb-0" style="opacity: 0.85;">Comunidad profesional</p>
        </RouterLink>
      </div>
      <div class="tu-card">
        <RouterView />
      </div>
    </div>
  </div>
</template>

<script setup>
import { RouterView, RouterLink } from 'vue-router'
</script>
