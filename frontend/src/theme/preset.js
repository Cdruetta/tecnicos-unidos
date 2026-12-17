import { definePreset } from '@primevue/themes'
import Aura from '@primevue/themes/aura'

/** Tema de la app: Aura con identidad azul y componentes más redondeados. */
export default definePreset(Aura, {
  semantic: {
    primary: {
      50: '{blue.50}',
      100: '{blue.100}',
      200: '{blue.200}',
      300: '{blue.300}',
      400: '{blue.400}',
      500: '{blue.500}',
      600: '{blue.600}',
      700: '{blue.700}',
      800: '{blue.800}',
      900: '{blue.900}',
      950: '{blue.950}',
    },
    formField: {
      borderRadius: '10px',
      paddingX: '0.875rem',
      paddingY: '0.625rem',
    },
    content: {
      borderRadius: '12px',
    },
    focusRing: {
      width: '2px',
      offset: '2px',
    },
  },
  components: {
    button: {
      root: {
        borderRadius: '10px',
        gap: '0.5rem',
      },
    },
    card: {
      root: {
        borderRadius: '14px',
        shadow: '0 8px 24px -16px rgba(15, 23, 42, 0.35)',
      },
      body: {
        padding: '1.25rem',
      },
    },
    inputtext: {
      root: {
        borderRadius: '10px',
      },
    },
    select: {
      root: {
        borderRadius: '10px',
      },
    },
  },
})
