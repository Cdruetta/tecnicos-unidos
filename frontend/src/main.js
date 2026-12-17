import { createApp } from 'vue'
import { createPinia } from 'pinia'
import PrimeVue from 'primevue/config'
import themePreset from './theme/preset'
import ToastService from 'primevue/toastservice'
import ConfirmationService from 'primevue/confirmationservice'

import App from './App.vue'
import router from './router'
import { initTheme } from './utils/theme'

import 'primeflex/primeflex.css'
import 'primeicons/primeicons.css'
import './assets/styles/main.css'

initTheme()

const app = createApp(App)

app.use(createPinia())
app.use(router)
app.use(PrimeVue, {
  theme: {
    preset: themePreset,
    options: {
      darkModeSelector: '.app-dark',
      // Permite que nuestros estilos ganen sin pelear con el orden de inyección.
      cssLayer: { name: 'primevue', order: 'primevue' },
    },
  },
})
app.use(ToastService)
app.use(ConfirmationService)

app.mount('#app')

// PWA: el service worker sólo se registra en producción y nunca cachea /api.
if (import.meta.env.PROD && 'serviceWorker' in navigator) {
  window.addEventListener('load', () => {
    navigator.serviceWorker.register('/sw.js').catch(() => {
      // Si falla, la app sigue funcionando como sitio web normal.
    })
  })
}
