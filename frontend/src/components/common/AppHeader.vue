<template>
  <header class="app-header">
    <div class="tu-container flex align-items-center justify-content-between py-3 gap-3">
      <RouterLink to="/" class="no-underline flex align-items-center gap-2">
        <span class="tu-logo-mark"><i class="pi pi-desktop"></i></span>
        <span class="tu-logo-text">TÉCNICOS UNIDOS</span>
      </RouterLink>

      <nav class="hidden md:flex align-items-center gap-2">
        <RouterLink to="/library" class="tu-header-link">Biblioteca</RouterLink>
        <RouterLink v-if="auth.isAuthenticated" to="/upload" class="tu-header-link">Subir</RouterLink>
        <RouterLink v-if="auth.isAuthenticated" to="/my-resources" class="tu-header-link">Mis recursos</RouterLink>
        <RouterLink v-if="auth.isAdmin" to="/admin" class="tu-header-link">
          <i class="pi pi-cog mr-1"></i>Admin
        </RouterLink>
      </nav>

      <div class="flex align-items-center gap-2">
        <Button
          :icon="isDark ? 'pi pi-sun' : 'pi pi-moon'"
          :aria-label="isDark ? 'Cambiar a modo claro' : 'Cambiar a modo oscuro'"
          :title="isDark ? 'Modo claro' : 'Modo oscuro'"
          severity="secondary"
          text
          class="tu-theme-toggle"
          @click="onToggleTheme"
        />
        <template v-if="auth.isAuthenticated">
          <Button
            icon="pi pi-user"
            :label="auth.user?.username || 'Perfil'"
            :aria-label="auth.user?.username || 'Perfil'"
            severity="secondary"
            text
            @click="$router.push('/profile')"
          />
          <Button icon="pi pi-sign-out" aria-label="Cerrar sesión" severity="danger" text @click="handleLogout" />
        </template>
        <template v-else>
          <Button label="Ingresar" icon="pi pi-sign-in" aria-label="Ingresar" text @click="$router.push('/login')" />
          <Button label="Registrarse" icon="pi pi-user-plus" aria-label="Registrarse" @click="$router.push('/register')" />
        </template>
      </div>
    </div>

    <!-- Menú móvil -->
    <nav class="md:hidden border-top-1 surface-border p-2 flex flex-wrap gap-2">
      <RouterLink to="/library" class="tu-header-link p-2">Biblioteca</RouterLink>
      <RouterLink v-if="auth.isAuthenticated" to="/upload" class="tu-header-link p-2">Subir</RouterLink>
      <RouterLink v-if="auth.isAuthenticated" to="/my-resources" class="tu-header-link p-2">Mis recursos</RouterLink>
      <RouterLink v-if="auth.isAdmin" to="/admin" class="tu-header-link p-2">Admin</RouterLink>
    </nav>
  </header>
</template>

<script setup>
import { ref } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import Button from 'primevue/button'
import { useAuthStore } from '@/stores/auth'
import { currentTheme, toggleTheme } from '@/utils/theme'

const auth = useAuthStore()
const router = useRouter()
const isDark = ref(currentTheme() === 'dark')

function onToggleTheme() {
  isDark.value = toggleTheme() === 'dark'
}

async function handleLogout() {
  await auth.logout()
  router.push('/')
}
</script>
