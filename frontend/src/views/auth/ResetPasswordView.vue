<template>
  <div>
    <h2 class="mt-0 mb-3 text-primary">Restablecer contraseña</h2>
    <p class="text-color-secondary text-sm mb-3">
      Ingresá tu nueva contraseña para recuperar el acceso a tu cuenta.
    </p>

    <div v-if="!token" class="flex flex-column gap-3">
      <div class="tu-alert tu-alert--error">
        El enlace para restablecer la contraseña no es válido o le falta el token.
      </div>
      <RouterLink to="/forgot-password" class="text-sm">Solicitar un nuevo enlace</RouterLink>
      <RouterLink to="/login" class="text-sm">Volver al inicio de sesión</RouterLink>
    </div>

    <form v-else @submit.prevent="handleSubmit" class="flex flex-column gap-3">
      <div>
        <label class="tu-label" for="new-password">Nueva contraseña</label>
        <Password
          id="new-password"
          v-model="newPassword"
          class="w-full"
          inputClass="w-full"
          toggleMask
          :feedback="false"
          required
          autofocus
        />
      </div>
      <div>
        <label class="tu-label" for="confirm-password">Confirmá la contraseña</label>
        <Password
          id="confirm-password"
          v-model="confirmPassword"
          class="w-full"
          inputClass="w-full"
          toggleMask
          :feedback="false"
          required
        />
      </div>

      <div v-if="error" class="tu-alert tu-alert--error">
        {{ error }}
      </div>

      <Button
        type="submit"
        label="Guardar nueva contraseña"
        icon="pi pi-check"
        :loading="loading"
        class="w-full"
      />

      <div class="text-center text-sm mt-2">
        <RouterLink to="/login">Volver al inicio de sesión</RouterLink>
      </div>
    </form>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useRoute, useRouter, RouterLink } from 'vue-router'
import Password from 'primevue/password'
import Button from 'primevue/button'
import { authService } from '@/services/auth.service'
import { errorMessage } from '@/utils/errors'

const route = useRoute()
const router = useRouter()

const token = computed(() => {
  const value = route.query.token
  return typeof value === 'string' ? value.trim() : ''
})

const newPassword = ref('')
const confirmPassword = ref('')
const loading = ref(false)
const error = ref('')

async function handleSubmit() {
  error.value = ''

  if (newPassword.value.length < 8) {
    error.value = 'La contraseña tiene que tener al menos 8 caracteres.'
    return
  }

  if (newPassword.value !== confirmPassword.value) {
    error.value = 'Las contraseñas no coinciden.'
    return
  }

  loading.value = true
  try {
    await authService.resetPassword(token.value, newPassword.value)
    await router.push({ name: 'login', query: { reset: 'success' } })
  } catch (e) {
    const detail = errorMessage(e, 'No se pudo restablecer la contraseña.')
    if (detail === 'Token de recuperación inválido o expirado') {
      error.value = 'El enlace para restablecer la contraseña es inválido o ya venció. Pedí uno nuevo.'
    } else {
      error.value = detail
    }
  } finally {
    loading.value = false
  }
}
</script>
