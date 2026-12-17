<template>
  <div>
    <h2 class="mt-0 mb-3 text-primary">Crear cuenta</h2>
    <form @submit.prevent="handleSubmit" class="flex flex-column gap-3">
      <div>
        <label class="block text-sm font-medium mb-1">Usuario</label>
        <InputText v-model="form.username" class="w-full" required />
      </div>
      <div>
        <label class="block text-sm font-medium mb-1">Email</label>
        <InputText v-model="form.email" type="email" class="w-full" required />
      </div>
      <div class="grid">
        <div class="col-6">
          <label class="block text-sm font-medium mb-1">Nombre</label>
          <InputText v-model="form.first_name" class="w-full" />
        </div>
        <div class="col-6">
          <label class="block text-sm font-medium mb-1">Apellido</label>
          <InputText v-model="form.last_name" class="w-full" />
        </div>
      </div>
      <div>
        <label class="block text-sm font-medium mb-1">Contraseña</label>
        <Password v-model="form.password" class="w-full" inputClass="w-full" toggleMask required />
      </div>

      <div v-if="error" class="p-2 border-round text-sm" style="background: #fee2e2; color: #991b1b;">
        {{ error }}
      </div>
      <div v-if="success" class="p-2 border-round text-sm" style="background: #dcfce7; color: #166534;">
        {{ success }}
      </div>

      <Button type="submit" label="Registrarse" icon="pi pi-user-plus" :loading="loading" class="w-full" />

      <div class="text-center text-sm mt-2">
        ¿Ya tenés cuenta? <RouterLink to="/login">Ingresá</RouterLink>
      </div>
    </form>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import InputText from 'primevue/inputtext'
import Password from 'primevue/password'
import Button from 'primevue/button'
import { useAuthStore } from '@/stores/auth'
import { errorMessage } from '@/utils/errors'

const auth = useAuthStore()
const router = useRouter()

const form = reactive({
  username: '',
  email: '',
  password: '',
  first_name: '',
  last_name: '',
})
const loading = ref(false)
const error = ref('')
const success = ref('')

async function handleSubmit() {
  loading.value = true
  error.value = ''
  success.value = ''
  try {
    await auth.register({ ...form })
    success.value = 'Cuenta creada correctamente. Redirigiendo al login…'
    setTimeout(() => router.push('/login'), 1200)
  } catch (e) {
    error.value = errorMessage(e, 'No se pudo crear la cuenta.')
  } finally {
    loading.value = false
  }
}
</script>
