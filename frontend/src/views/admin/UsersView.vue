<template>
  <div>
    <div class="flex align-items-center justify-content-between mb-3">
      <div>
        <h1 class="tu-page-title">Usuarios</h1>
        <p class="tu-page-subtitle">{{ total }} usuarios registrados</p>
      </div>
      <Button label="Crear usuario" icon="pi pi-user-plus" @click="openCreate" />
    </div>

    <div class="tu-card p-0">
      <DataTable :value="users" :loading="loading" paginator :rows="20" :totalRecords="total"
                 :lazy="true" :first="first" @page="onPage">
        <Column field="id" header="ID" style="width: 70px" />
        <Column field="username" header="Usuario" />
        <Column field="email" header="Email" />
        <Column field="role" header="Rol" style="width: 100px">
          <template #body="{ data }">
            <Tag :value="data.role" :severity="data.role === 'ADMIN' ? 'danger' : 'info'" />
          </template>
        </Column>
        <Column field="is_active" header="Activo" style="width: 100px">
          <template #body="{ data }">
            <Tag :value="data.is_active ? 'Sí' : 'No'" :severity="data.is_active ? 'success' : 'secondary'" />
          </template>
        </Column>
        <Column header="Acciones" style="width: 220px">
          <template #body="{ data }">
            <div class="flex gap-1">
              <Button icon="pi pi-pencil" size="small" text @click="openEdit(data)" />
              <Button
                :icon="data.is_active ? 'pi pi-ban' : 'pi pi-check'"
                size="small"
                text
                :severity="data.is_active ? 'warn' : 'success'"
                @click="toggleActive(data)"
              />
              <Button icon="pi pi-key" size="small" text severity="secondary" @click="openResetPw(data)" />
              <Button icon="pi pi-trash" size="small" text severity="danger" @click="confirmDelete(data)" />
            </div>
          </template>
        </Column>
      </DataTable>
    </div>

    <!-- Dialog crear/editar -->
    <Dialog v-model:visible="dialogVisible" :header="editMode ? 'Editar usuario' : 'Crear usuario'" modal :style="{ width: '500px' }">
      <div class="flex flex-column gap-3">
        <div v-if="!editMode">
          <label class="block text-sm font-medium mb-1">Usuario</label>
          <InputText v-model="form.username" class="w-full" />
        </div>
        <div>
          <label class="block text-sm font-medium mb-1">Email</label>
          <InputText v-model="form.email" type="email" class="w-full" />
        </div>
        <div v-if="!editMode">
          <label class="block text-sm font-medium mb-1">Contraseña</label>
          <Password v-model="form.password" class="w-full" inputClass="w-full" toggleMask :feedback="false" />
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
          <label class="block text-sm font-medium mb-1">Rol</label>
          <Select v-model="form.role" :options="['USER', 'ADMIN']" class="w-full" />
        </div>
      </div>
      <template #footer>
        <Button label="Cancelar" text severity="secondary" @click="dialogVisible = false" />
        <Button label="Guardar" icon="pi pi-check" :loading="saving" @click="save" />
      </template>
    </Dialog>

    <!-- Dialog reset password -->
    <Dialog v-model:visible="pwDialogVisible" header="Restablecer contraseña" modal :style="{ width: '420px' }">
      <div class="flex flex-column gap-3">
        <p class="m-0">Usuario: <strong>{{ selectedUser?.username }}</strong></p>
        <div>
          <label class="block text-sm font-medium mb-1">Nueva contraseña</label>
          <Password v-model="newPassword" class="w-full" inputClass="w-full" toggleMask />
        </div>
      </div>
      <template #footer>
        <Button label="Cancelar" text severity="secondary" @click="pwDialogVisible = false" />
        <Button label="Restablecer" icon="pi pi-key" :loading="savingPw" @click="resetPassword" />
      </template>
    </Dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useConfirm } from 'primevue/useconfirm'
import { useToast } from 'primevue/usetoast'
import DataTable from 'primevue/datatable'
import Column from 'primevue/column'
import Button from 'primevue/button'
import Tag from 'primevue/tag'
import Dialog from 'primevue/dialog'
import InputText from 'primevue/inputtext'
import Password from 'primevue/password'
import Select from 'primevue/select'
import { adminService } from '@/services/admin.service'
import { errorMessage } from '@/utils/errors'

const confirm = useConfirm()
const toast = useToast()

const users = ref([])
const total = ref(0)
const loading = ref(false)
const first = ref(0)

const dialogVisible = ref(false)
const editMode = ref(false)
const saving = ref(false)
const selectedId = ref(null)

const pwDialogVisible = ref(false)
const savingPw = ref(false)
const newPassword = ref('')
const selectedUser = ref(null)

const form = reactive({
  username: '',
  email: '',
  password: '',
  first_name: '',
  last_name: '',
  role: 'USER',
})

async function load() {
  loading.value = true
  try {
    const data = await adminService.listUsers({ page: Math.floor(first.value / 20) + 1, page_size: 20 })
    users.value = data.items || []
    total.value = data.total || 0
  } finally {
    loading.value = false
  }
}

function onPage(event) {
  first.value = event.first
  load()
}

function openCreate() {
  editMode.value = false
  selectedId.value = null
  Object.assign(form, { username: '', email: '', password: '', first_name: '', last_name: '', role: 'USER' })
  dialogVisible.value = true
}

function openEdit(u) {
  editMode.value = true
  selectedId.value = u.id
  Object.assign(form, {
    username: u.username, email: u.email, password: '',
    first_name: u.first_name || '', last_name: u.last_name || '', role: u.role,
  })
  dialogVisible.value = true
}

async function save() {
  saving.value = true
  try {
    if (editMode.value) {
      await adminService.updateUser(selectedId.value, {
        email: form.email, first_name: form.first_name || null,
        last_name: form.last_name || null, role: form.role,
      })
      toast.add({ severity: 'success', summary: 'Usuario actualizado', life: 3000 })
    } else {
      await adminService.createUser({
        username: form.username, email: form.email, password: form.password,
        first_name: form.first_name || null, last_name: form.last_name || null,
        role: form.role,
      })
      toast.add({ severity: 'success', summary: 'Usuario creado', life: 3000 })
    }
    dialogVisible.value = false
    load()
  } catch (e) {
    toast.add({ severity: 'error', summary: 'Error', detail: errorMessage(e, 'No se pudo guardar'), life: 3000 })
  } finally {
    saving.value = false
  }
}

async function toggleActive(u) {
  try {
    if (u.is_active) await adminService.deactivateUser(u.id)
    else await adminService.activateUser(u.id)
    toast.add({ severity: 'success', summary: u.is_active ? 'Desactivado' : 'Activado', life: 3000 })
    load()
  } catch (e) {
    toast.add({ severity: 'error', summary: 'Error', detail: 'No se pudo cambiar estado', life: 3000 })
  }
}

function openResetPw(u) {
  selectedUser.value = u
  newPassword.value = ''
  pwDialogVisible.value = true
}

async function resetPassword() {
  if (!newPassword.value || newPassword.value.length < 8) {
    toast.add({ severity: 'warn', summary: 'Contraseña inválida', detail: 'Mínimo 8 caracteres', life: 3000 })
    return
  }
  savingPw.value = true
  try {
    await adminService.resetUserPassword(selectedUser.value.id, newPassword.value)
    toast.add({ severity: 'success', summary: 'Contraseña restablecida', life: 3000 })
    pwDialogVisible.value = false
  } catch (e) {
    toast.add({ severity: 'error', summary: 'Error', detail: 'No se pudo restablecer', life: 3000 })
  } finally {
    savingPw.value = false
  }
}

function confirmDelete(u) {
  confirm.require({
    message: `¿Eliminar al usuario "${u.username}"?`,
    header: 'Confirmar eliminación',
    icon: 'pi pi-exclamation-triangle',
    acceptLabel: 'Eliminar',
    rejectLabel: 'Cancelar',
    acceptClass: 'p-button-danger',
    accept: async () => {
      try {
        await adminService.deleteUser(u.id)
        toast.add({ severity: 'success', summary: 'Usuario eliminado', life: 3000 })
        load()
      } catch (e) {
        toast.add({ severity: 'error', summary: 'Error', detail: errorMessage(e, 'No se pudo eliminar'), life: 3000 })
      }
    },
  })
}

onMounted(load)
</script>
