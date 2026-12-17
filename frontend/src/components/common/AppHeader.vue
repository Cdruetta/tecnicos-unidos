<template>
  <header class="app-header bg-white border-bottom-1 surface-border">
    <div class="tu-container flex align-items-center justify-content-between py-3">
      <div class="flex align-items-center gap-3">
        <RouterLink to="/" class="no-underline flex align-items-center gap-2">
          <i class="pi pi-desktop text-primary" style="font-size: 1.75rem;"></i>
          <span class="text-primary font-bold" style="font-size: 1.25rem; letter-spacing: 0.5px;">TÉCNICOS UNIDOS</span>
        </RouterLink>
      </div>

      <nav class="hidden md:flex align-items-center gap-3">
        <RouterLink to="/library" class="header-link">Biblioteca</RouterLink>
        <RouterLink v-if="auth.isAuthenticated" to="/upload" class="header-link">Subir</RouterLink>
        <RouterLink v-if="auth.isAuthenticated" to="/my-resources" class="header-link">Mis recursos</RouterLink>
        <RouterLink v-if="auth.isAdmin" to="/admin" class="header-link">
          <i class="pi pi-cog mr-1"></i>Admin
        </RouterLink>
      </nav>

      <div class="flex align-items-center gap-2">
        <template v-if="auth.isAuthenticated">
          <Button
            icon="pi pi-user"
            :label="auth.user?.username || 'Perfil'"
            severity="secondary"
            text
            @click="$router.push('/profile')"
          />
          <Button icon="pi pi-sign-out" severity="danger" text @click="handleLogout" />
        </template>
        <template v-else>
          <Button label="Ingresar" text @click="$router.push('/login')" />
          <Button label="Registrarse" @click="$router.push('/register')" />
        </template>
      </div>
    </div>

    <!-- Menú móvil -->
    <nav class="md:hidden border-top-1 surface-border p-2 flex flex-wrap gap-2">
      <RouterLink to="/library" class="header-link p-2">Biblioteca</RouterLink>
      <RouterLink v-if="auth.isAuthenticated" to="/upload" class="header-link p-2">Subir</RouterLink>
      <RouterLink v-if="auth.isAuthenticated" to="/my-resources" class="header-link p-2">Mis recursos</RouterLink>
      <RouterLink v-if="auth.isAdmin" to="/admin" class="header-link p-2">Admin</RouterLink>
    </nav>
  </header>
</template>

<script setup>
import { RouterLink, useRouter } from 'vue-router'
import Button from 'primevue/button'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const router = useRouter()

async function handleLogout() {
  await auth.logout()
  router.push('/')
}
</script>

<style scoped>
.app-header {
  position: sticky;
  top: 0;
  z-index: 100;
}
.header-link {
  color: var(--tu-text);
  font-weight: 500;
  padding: 0.5rem 0.75rem;
  border-radius: 6px;
}
.header-link:hover {
  background: #f1f5f9;
  text-decoration: none;
}
.header-link.router-link-active {
  background: #dbeafe;
  color: var(--tu-primary);
}
</style>
