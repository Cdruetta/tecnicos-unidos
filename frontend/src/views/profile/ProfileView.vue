<template>
  <div class="tu-container py-4">
    <div class="mb-4">
      <h1 class="tu-page-title">Mi perfil</h1>
      <p class="tu-page-subtitle">Gestioná tu información personal y contraseña</p>
    </div>

    <div class="grid">
      <div class="col-12 lg:col-6">
        <div class="tu-card">
          <h3 class="mt-0">Datos personales</h3>
          <form @submit.prevent="saveProfile" class="flex flex-column gap-3">
            <div>
              <label class="block text-sm font-medium mb-1">Usuario</label>
              <InputText :modelValue="auth.user?.username" class="w-full" disabled />
            </div>
            <div>
              <label class="block text-sm font-medium mb-1">Email</label>
              <InputText v-model="profileForm.email" type="email" class="w-full" />
            </div>
            <div class="grid">
              <div class="col-6">
                <label class="block text-sm font-medium mb-1">Nombre</label>
                <InputText v-model="profileForm.first_name" class="w-full" />
              </div>
              <div class="col-6">
                <label class="block text-sm font-medium mb-1">Apellido</label>
                <InputText v-model="profileForm.last_name" class="w-full" />
              </div>
            </div>
            <div v-if="profileError" class="p-2 border-round text-sm" style="background: #fee2e2; color: #991b1b;">
              {{ profileError }}
            </div>
            <div class="flex justify-content-end">
              <Button type="submit" label="Guardar cambios" icon="pi pi-check" :loading="savingProfile" />
            </div>
          </form>
        </div>
      </div>

      <div class="col-12 lg:col-6">
        <div class="tu-card">
          <h3 class="mt-0">Cambiar contraseña</h3>
          <form @submit.prevent="changePassword" class="flex flex-column gap-3">
            <div>
              <label class="block text-sm font-medium mb-1">Contraseña actual</label>
              <Password v-model="pwForm.current_password" class="w-full" inputClass="w-full" toggleMask :feedback="false" required />
            </div>
            <div>
              <label class="block text-sm font-medium mb-1">Nueva contraseña</label>
              <Password v-model="pwForm.new_password" class="w-full" inputClass="w-full" toggleMask required />
            </div>
            <div v-if="pwError" class="p-2 border-round text-sm" style="background: #fee2e2; color: #991b1b;">
              {{ pwError }}
            </div>
            <div class="flex justify-content-end">
              <Button type="submit" label="Cambiar contraseña" icon="pi pi-lock" :loading="savingPw" />
            </div>
          </form>
        </div>

        <div class="tu-card mt-3">
          <h3 class="mt-0">Estadísticas</h3>
          <div class="flex flex-column gap-2 text-sm">
            <div class="flex justify-content-between">
              <span class="text-color-secondary">Fecha de registro</span>
              <strong>{{ formatRegistrationDate(auth.user?.created_at) }}</strong>
            </div>
            <div class="flex justify-content-between">
              <span class="text-color-secondary">Último login</span>
              <strong>{{ formatRegistrationDate(auth.user?.last_login_at) }}</strong>
            </div>
            <div class="flex justify-content-between">
              <span class="text-color-secondary">Espacio usado</span>
              <strong>{{ formatSize(auth.user?.storage_used_bytes) }}</strong>
            </div>
          </div>
          <Divider />
          <div class="flex gap-2">
            <Button label="Mis recursos" icon="pi pi-folder" outlined size="small" @click="$router.push('/my-resources')" />
            <Button label="Mis descargas" icon="pi pi-download" outlined size="small" @click="$router.push('/my-downloads')" />
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref, onMounted } from 'vue'
import { useToast } from 'primevue/usetoast'
import InputText from 'primevue/inputtext'
import Password from 'primevue/password'
import Button from 'primevue/button'
import Divider from 'primevue/divider'
import { authService } from '@/services/auth.service'
import { useAuthStore } from '@/stores/auth'
import { formatSize, formatDateTime } from '@/utils/format'
import { errorMessage } from '@/utils/errors'

const auth = useAuthStore()
const toast = useToast()

const profileForm = reactive({
  email: auth.user?.email || '',
  first_name: auth.user?.first_name || '',
  last_name: auth.user?.last_name || '',
})
const pwForm = reactive({ current_password: '', new_password: '' })
const savingProfile = ref(false)
const savingPw = ref(false)
const profileError = ref('')
const pwError = ref('')

function formatRegistrationDate(iso) {
  return formatDateTime(iso) || '—'
}

async function saveProfile() {
  savingProfile.value = true
  profileError.value = ''
  try {
    const updated = await authService.updateProfile({
      email: profileForm.email,
      first_name: profileForm.first_name || null,
      last_name: profileForm.last_name || null,
    })
    auth.updateUser(updated)
    toast.add({ severity: 'success', summary: 'Perfil actualizado', life: 3000 })
  } catch (e) {
    profileError.value = errorMessage(e, 'No se pudo guardar.')
  } finally {
    savingProfile.value = false
  }
}

async function changePassword() {
  savingPw.value = true
  pwError.value = ''
  try {
    await authService.changePassword(pwForm.current_password, pwForm.new_password)
    pwForm.current_password = ''
    pwForm.new_password = ''
    toast.add({ severity: 'success', summary: 'Contraseña cambiada', detail: 'Se cerraron tus otras sesiones', life: 3000 })
  } catch (e) {
    pwError.value = errorMessage(e, 'No se pudo cambiar la contraseña.')
  } finally {
    savingPw.value = false
  }
}

onMounted(async () => {
  try {
    await auth.refreshProfile()
    profileForm.email = auth.user?.email || ''
    profileForm.first_name = auth.user?.first_name || ''
    profileForm.last_name = auth.user?.last_name || ''
  } catch (e) {
    // ignorar
  }
})
</script>
