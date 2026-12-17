<template>
  <div class="layout-admin min-h-screen flex flex-column">
    <AppHeader />
    <div class="flex flex-column md:flex-row flex-1">
      <aside class="tu-sidebar">
        <p class="tu-sidebar-title">Administración</p>
        <nav class="flex flex-column gap-1">
          <RouterLink
            v-for="item in menu"
            :key="item.name"
            :to="{ name: item.name }"
            class="tu-sidebar-link no-underline"
          >
            <i :class="item.icon"></i>
            <span>{{ item.label }}</span>
          </RouterLink>
        </nav>
      </aside>
      <main class="tu-admin-main">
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
