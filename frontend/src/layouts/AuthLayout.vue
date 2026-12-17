<template>
  <div class="tu-auth">
    <div class="tu-auth-inner">
      <RouterLink to="/" class="tu-auth-brand no-underline">
        <h1>TÉCNICOS UNIDOS</h1>
        <p>Comunidad profesional</p>
      </RouterLink>
      <div class="tu-card tu-auth-card">
        <RouterView />
      </div>
    </div>
  </div>
</template>

<script setup>
import { RouterView, RouterLink } from 'vue-router'
</script>
