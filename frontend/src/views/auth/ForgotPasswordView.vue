<template>
  <div>
    <h2 class="mt-0 mb-3 text-primary">Recuperar contraseña</h2>
    <p class="text-color-secondary text-sm mb-3">
      Ingresá tu email y te vamos a enviar instrucciones para restablecer tu contraseña.
    </p>
    <form @submit.prevent="handleSubmit" class="flex flex-column gap-3">
      <div>
        <label class="tu-label" for="forgot-email">Email</label>
        <InputText id="forgot-email" v-model="email" type="email" class="w-full" required autofocus />
      </div>

      <div v-if="sent" class="tu-alert tu-alert--success">
        Si el email existe, te enviamos instrucciones para restablecer tu contraseña.
      </div>

      <Button type="submit" label="Enviar instrucciones" icon="pi pi-envelope" :loading="loading" class="w-full" />

      <div class="text-center text-sm mt-2">
        <RouterLink to="/login">Volver al inicio de sesión</RouterLink>
      </div>
    </form>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { RouterLink } from 'vue-router'
import InputText from 'primevue/inputtext'
import Button from 'primevue/button'
import { authService } from '@/services/auth.service'

const email = ref('')
const loading = ref(false)
const sent = ref(false)

async function handleSubmit() {
  loading.value = true
  try {
    await authService.forgotPassword(email.value)
    sent.value = true
  } catch (e) {
    // no revelamos si el email existe o no
    sent.value = true
  } finally {
    loading.value = false
  }
}
</script>
