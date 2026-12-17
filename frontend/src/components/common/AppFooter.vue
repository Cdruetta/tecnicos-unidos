<template>
  <footer class="app-footer border-top-1 surface-border bg-white mt-6">
    <div class="tu-container py-4 flex flex-column md:flex-row align-items-center justify-content-between gap-3">
      <div class="flex align-items-center gap-2">
        <i class="pi pi-desktop text-primary"></i>
        <span class="text-color-secondary">TÉCNICOS UNIDOS &copy; {{ year }}</span>
      </div>
      <nav class="flex gap-3 text-sm">
        <RouterLink to="/library" class="text-color-secondary">Biblioteca</RouterLink>
        <template v-if="auth.isAuthenticated">
          <RouterLink to="/profile" class="text-color-secondary">Mi perfil</RouterLink>
          <RouterLink to="/my-downloads" class="text-color-secondary">Mis descargas</RouterLink>
        </template>
        <template v-else>
          <RouterLink to="/register" class="text-color-secondary">Registrarse</RouterLink>
          <RouterLink to="/login" class="text-color-secondary">Ingresar</RouterLink>
        </template>
      </nav>
    </div>
  </footer>
</template>

<script setup>
import { RouterLink } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const year = new Date().getFullYear()
</script>
