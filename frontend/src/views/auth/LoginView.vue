<template>
  <div>
    <h2 class="mt-0 mb-3 text-primary">Ingresar</h2>
    <form @submit.prevent="handleSubmit" class="flex flex-column gap-3">
      <div v-if="resetSuccess" class="tu-alert tu-alert--success">
        Tu contraseña se actualizó correctamente. Ya podés iniciar sesión.
      </div>

      <div>
        <label class="tu-label" for="login-email">Email</label>
        <InputText id="login-email" v-model="email" type="email" class="w-full" required autofocus />
      </div>
      <div>
        <label class="tu-label" for="login-password">Contraseña</label>
        <Password
          id="login-password"
          v-model="password"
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

      <Button type="submit" label="Ingresar" icon="pi pi-sign-in" :loading="loading" class="w-full" />

      <div class="text-center text-sm mt-2">
        <RouterLink to="/forgot-password">¿Olvidaste tu contraseña?</RouterLink>
      </div>
      <div class="text-center text-sm">
        ¿No tenés cuenta? <RouterLink to="/register">Registrate</RouterLink>
      </div>
    </form>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useRouter, useRoute, RouterLink } from 'vue-router'
import InputText from 'primevue/inputtext'
import Password from 'primevue/password'
import Button from 'primevue/button'
import { useAuthStore } from '@/stores/auth'
import { errorMessage } from '@/utils/errors'

const auth = useAuthStore()
const router = useRouter()
const route = useRoute()

const email = ref('')
const password = ref('')
const loading = ref(false)
const error = ref('')
const resetSuccess = computed(() => route.query.reset === 'success')

async function handleSubmit() {
  loading.value = true
  error.value = ''
  try {
    await auth.login(email.value, password.value)
    const redirect = route.query.redirect || '/'
    router.push(redirect)
  } catch (e) {
    const detail = errorMessage(e, 'No se pudo iniciar sesión.')
    if (detail === 'Credenciales inválidas') error.value = 'El email o la contraseña son incorrectos.'
    else if (detail === 'Cuenta bloqueada temporalmente') error.value = 'Tu cuenta está bloqueada temporalmente. Probá más tarde.'
    else error.value = detail || 'No se pudo iniciar sesión.'
  } finally {
    loading.value = false
  }
}
</script>
