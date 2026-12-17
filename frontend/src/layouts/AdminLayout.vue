<template>
  <div class="layout-admin min-h-screen flex flex-column">
    <AppHeader />
    <div class="flex flex-1">
      <aside class="admin-sidebar bg-white border-right-1 surface-border p-3" style="width: 250px;">
        <h3 class="mt-0 mb-3 text-primary">Administración</h3>
        <nav class="flex flex-column gap-1">
          <RouterLink
            v-for="item in menu"
            :key="item.name"
            :to="{ name: item.name }"
            class="admin-link p-2 border-round no-underline flex align-items-center gap-2"
            :class="{ 'admin-link-active': $route.name === item.name }"
          >
            <i :class="item.icon"></i>
            <span>{{ item.label }}</span>
          </RouterLink>
        </nav>
      </aside>
      <main class="flex-1 p-4" style="background: var(--tu-bg);">
        <RouterView />
      </main>
    </div>
  </div>
</template>

<script setup>
import { RouterView, RouterLink } from 'vue-router'
import AppHeader from '@/components/common/AppHeader.vue'

const menu = [
  { name: 'admin-dashboard', label: 'Dashboard', icon: 'pi pi-chart-line' },
  { name: 'admin-users', label: 'Usuarios', icon: 'pi pi-users' },
  { name: 'admin-resources', label: 'Recursos', icon: 'pi pi-folder-open' },
  { name: 'admin-categories', label: 'Categorías', icon: 'pi pi-tags' },
  { name: 'admin-tags', label: 'Etiquetas', icon: 'pi pi-tag' },
  { name: 'admin-statistics', label: 'Estadísticas', icon: 'pi pi-chart-bar' },
  { name: 'admin-audit', label: 'Auditoría', icon: 'pi pi-history' },
]
</script>

<style scoped>
.admin-link {
  color: var(--tu-text);
  transition: background-color 0.15s;
}
.admin-link:hover {
  background: #f1f5f9;
  text-decoration: none;
}
.admin-link-active {
  background: #dbeafe;
  color: var(--tu-primary);
  font-weight: 600;
}
</style>
