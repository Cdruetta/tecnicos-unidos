import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const routes = [
  // ---------- Públicas ----------
  {
    path: '/',
    name: 'home',
    component: () => import('@/views/HomeView.vue'),
    meta: { layout: 'default' },
  },
  {
    path: '/login',
    name: 'login',
    component: () => import('@/views/auth/LoginView.vue'),
    meta: { layout: 'auth', guestOnly: true },
  },
  {
    path: '/register',
    name: 'register',
    component: () => import('@/views/auth/RegisterView.vue'),
    meta: { layout: 'auth', guestOnly: true },
  },
  {
    path: '/forgot-password',
    name: 'forgot-password',
    component: () => import('@/views/auth/ForgotPasswordView.vue'),
    meta: { layout: 'auth', guestOnly: true },
  },
  {
    path: '/reset-password',
    name: 'reset-password',
    component: () => import('@/views/auth/ResetPasswordView.vue'),
    meta: { layout: 'auth', guestOnly: true },
  },

  // ---------- Biblioteca ----------
  {
    path: '/library',
    name: 'library',
    component: () => import('@/views/library/LibraryView.vue'),
    meta: { layout: 'default' },
  },
  {
    path: '/resources/:id',
    name: 'resource-detail',
    component: () => import('@/views/library/ResourceDetailView.vue'),
    meta: { layout: 'default' },
  },
  {
    path: '/upload',
    name: 'resource-upload',
    component: () => import('@/views/library/UploadResourceView.vue'),
    meta: { layout: 'default', requiresAuth: true },
  },
  {
    path: '/resources/:id/edit',
    name: 'resource-edit',
    component: () => import('@/views/library/EditResourceView.vue'),
    meta: { layout: 'default', requiresAuth: true },
  },

  // ---------- Perfil ----------
  {
    path: '/profile',
    name: 'profile',
    component: () => import('@/views/profile/ProfileView.vue'),
    meta: { layout: 'default', requiresAuth: true },
  },
  {
    path: '/my-resources',
    name: 'my-resources',
    component: () => import('@/views/profile/MyResourcesView.vue'),
    meta: { layout: 'default', requiresAuth: true },
  },
  {
    path: '/my-downloads',
    name: 'my-downloads',
    component: () => import('@/views/profile/MyDownloadsView.vue'),
    meta: { layout: 'default', requiresAuth: true },
  },

  // ---------- Admin ----------
  {
    path: '/admin',
    component: () => import('@/layouts/AdminLayout.vue'),
    meta: { requiresAuth: true, requiresAdmin: true },
    children: [
      {
        path: '',
        name: 'admin-dashboard',
        component: () => import('@/views/admin/DashboardView.vue'),
        meta: { title: 'Resumen' },
      },
      { path: 'dashboard', redirect: { name: 'admin-dashboard' } },
      {
        path: 'users',
        name: 'admin-users',
        component: () => import('@/views/admin/UsersView.vue'),
        meta: { title: 'Usuarios' },
      },
      {
        path: 'resources',
        name: 'admin-resources',
        component: () => import('@/views/admin/ResourcesView.vue'),
        meta: { title: 'Recursos' },
      },
      {
        path: 'categories',
        name: 'admin-categories',
        component: () => import('@/views/admin/CategoriesView.vue'),
        meta: { title: 'Categorías' },
      },
      {
        path: 'tags',
        name: 'admin-tags',
        component: () => import('@/views/admin/TagsView.vue'),
        meta: { title: 'Etiquetas' },
      },
      { path: 'statistics', redirect: { name: 'admin-dashboard' } },
      {
        path: 'audit',
        name: 'admin-audit',
        component: () => import('@/views/admin/AuditView.vue'),
        meta: { title: 'Auditoría' },
      },
      {
        path: 'pricing',
        name: 'admin-pricing',
        component: () => import('@/views/admin/PricingView.vue'),
        meta: { title: 'Tarifas', requiresAuth: true, requiresAdmin: true },
      },
    ],
  },

  // ---------- 404 ----------
  {
    path: '/:pathMatch(.*)*',
    name: 'not-found',
    component: () => import('@/views/NotFoundView.vue'),
    meta: { layout: 'default' },
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior: () => ({ top: 0 }),
})

router.beforeEach((to) => {
  const auth = useAuthStore()

  if (to.meta.requiresAuth && !auth.isAuthenticated) {
    return { name: 'login', query: { redirect: to.fullPath } }
  }

  if (to.meta.requiresAdmin && !auth.isAdmin) {
    return { name: 'home' }
  }

  if (to.meta.guestOnly && auth.isAuthenticated) {
    return { name: 'home' }
  }

  return true
})

export default router
