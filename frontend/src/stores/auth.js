import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { authService } from '@/services/auth.service'

function readStoredUser() {
  try {
    return JSON.parse(localStorage.getItem('user') || 'null')
  } catch {
    localStorage.removeItem('user')
    return null
  }
}

export const useAuthStore = defineStore('auth', () => {
  const user = ref(readStoredUser())
  const accessToken = ref(localStorage.getItem('access_token') || null)

  const isAuthenticated = computed(() => !!accessToken.value && !!user.value)
  const isAdmin = computed(() => user.value?.role === 'ADMIN')

  function setSession(token, userData) {
    accessToken.value = token
    user.value = userData
    localStorage.setItem('access_token', token)
    localStorage.setItem('user', JSON.stringify(userData))
  }

  function clearSession() {
    accessToken.value = null
    user.value = null
    localStorage.removeItem('access_token')
    localStorage.removeItem('user')
  }

  async function login(email, password) {
    const data = await authService.login(email, password)
    // Obtener perfil completo (incluye role)
    localStorage.setItem('access_token', data.access_token)
    const profile = await authService.getProfile()
    setSession(data.access_token, profile)
    return profile
  }

  async function register(payload) {
    return authService.register(payload)
  }

  async function logout() {
    await authService.logout()
    clearSession()
  }

  async function refreshProfile() {
    if (!accessToken.value) return null
    const profile = await authService.getProfile()
    user.value = profile
    localStorage.setItem('user', JSON.stringify(profile))
    return profile
  }

  function updateUser(partial) {
    user.value = { ...user.value, ...partial }
    localStorage.setItem('user', JSON.stringify(user.value))
  }

  return {
    user, accessToken, isAuthenticated, isAdmin,
    login, register, logout, refreshProfile, setSession, clearSession, updateUser,
  }
})
