import { defineStore } from 'pinia'
import { ref } from 'vue'
import { adminService } from '@/services/admin.service'

export const useAdminStore = defineStore('admin', () => {
  const dashboard = ref(null)
  const users = ref([])
  const usersTotal = ref(0)
  const audit = ref([])
  const auditTotal = ref(0)
  const loading = ref(false)

  async function fetchDashboard() {
    loading.value = true
    try {
      dashboard.value = await adminService.dashboard()
      return dashboard.value
    } finally {
      loading.value = false
    }
  }

  async function fetchUsers(params = {}) {
    loading.value = true
    try {
      const data = await adminService.listUsers(params)
      users.value = data.items || []
      usersTotal.value = data.total || 0
      return data
    } finally {
      loading.value = false
    }
  }

  async function fetchAudit(params = {}) {
    loading.value = true
    try {
      const data = await adminService.listAudit(params)
      audit.value = data.items || []
      auditTotal.value = data.total || 0
      return data
    } finally {
      loading.value = false
    }
  }

  return {
    dashboard, users, usersTotal, audit, auditTotal, loading,
    fetchDashboard, fetchUsers, fetchAudit,
  }
})
