<template>
  <div>
    <h2 class="mt-0 mb-3 text-primary">Recuperar contraseña</h2>
    <p class="text-color-secondary text-sm mb-3">
      Ingresá tu email y te enviaremos instrucciones para restablecer tu contraseña.
    </p>
    <form @submit.prevent="handleSubmit" class="flex flex-column gap-3">
      <div>
        <label class="block text-sm font-medium mb-1">Email</label>
        <InputText v-model="email" type="email" class="w-full" required autofocus />
      </div>

      <div v-if="sent" class="p-2 border-round text-sm" style="background: #dcfce7; color: #166534;">
        Si el email existe, te enviamos instrucciones.
      </div>

      <Button type="submit" label="Enviar instrucciones" icon="pi pi-envelope" :loading="loading" class="w-full" />

      <div class="text-center text-sm mt-2">
        <RouterLink to="/login">Volver al login</RouterLink>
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
