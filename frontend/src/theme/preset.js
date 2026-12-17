import { definePreset } from '@primevue/themes'
import Aura from '@primevue/themes/aura'

/** App theme: Aura with slate/blue identity and sober 8px radius. */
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
      borderRadius: '8px',
      paddingX: '0.875rem',
      paddingY: '0.625rem',
    },
    content: {
      borderRadius: '8px',
    },
    focusRing: {
      width: '2px',
      offset: '2px',
    },
  },
  components: {
    button: {
      root: {
        borderRadius: '8px',
        gap: '0.5rem',
      },
    },
    card: {
      root: {
        borderRadius: '8px',
        shadow: 'none',
      },
      body: {
        padding: '1rem',
      },
    },
    inputtext: {
      root: {
        borderRadius: '8px',
      },
    },
    select: {
      root: {
        borderRadius: '8px',
      },
    },
  },
})
