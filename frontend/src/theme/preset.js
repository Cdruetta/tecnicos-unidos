import { definePreset } from '@primevue/themes'
import Aura from '@primevue/themes/aura'

/**
 * Estilo B · Repositorio.
 * Los colores viven en main.css; el preset sólo los referencia para que
 * PrimeVue use exactamente los mismos tokens que el resto de la interfaz.
 */
const c = (name) => `var(--tu-${name})`

/** Tema de la app: Aura adaptado a superficies planas y acento azul. */
export default definePreset(Aura, {
  primitive: {
    // Paletas usadas por los severity de PrimeVue, enlazadas a nuestros tokens.
    green: {
      50: c('success-soft'), 100: c('success-soft'), 200: c('success-border'),
      300: c('success-border'), 400: c('success'), 500: c('success'),
      600: c('success'), 700: c('success'), 800: c('success'), 900: c('success'),
    },
    sky: {
      50: c('accent-50'), 100: c('accent-100'), 200: c('accent-200'),
      300: c('accent-300'), 400: c('accent-400'), 500: c('accent'),
      600: c('accent-hover'), 700: c('accent-active'), 800: c('accent-800'),
      900: c('accent-900'),
    },
    orange: {
      50: c('warning-soft'), 100: c('warning-soft'), 200: c('warning-border'),
      300: c('warning-border'), 400: c('warning'), 500: c('warning'),
      600: c('warning'), 700: c('warning'), 800: c('warning'), 900: c('warning'),
    },
    red: {
      50: c('danger-soft'), 100: c('danger-soft'), 200: c('danger-border'),
      300: c('danger-border'), 400: c('danger'), 500: c('danger'),
      600: c('danger'), 700: c('danger'), 800: c('danger'), 900: c('danger'),
    },
  },
  semantic: {
    transitionDuration: '0.15s',
    focusRing: {
      width: '2px',
      style: 'solid',
      color: c('accent'),
      offset: '2px',
      shadow: 'none',
    },
    primary: {
      50: c('accent-50'),
      100: c('accent-100'),
      200: c('accent-200'),
      300: c('accent-300'),
      400: c('accent-400'),
      500: c('accent'),
      600: c('accent-hover'),
      700: c('accent-active'),
      800: c('accent-800'),
      900: c('accent-900'),
      950: c('accent-950'),
    },
    formField: {
      borderRadius: c('radius'),
      paddingX: '0.7rem',
      paddingY: '0.45rem',
      sm: {
        fontSize: '0.8rem',
        paddingX: '0.6rem',
        paddingY: '0.35rem',
      },
      lg: {
        fontSize: '1rem',
        paddingX: '0.8rem',
        paddingY: '0.55rem',
      },
      focusRing: {
        width: '0',
        style: 'none',
        color: c('accent'),
        offset: '0',
        shadow: 'none',
      },
    },
    list: {
      option: {
        borderRadius: c('radius-sm'),
      },
    },
    content: {
      borderRadius: c('radius'),
    },
    navigation: {
      item: {
        borderRadius: c('radius-sm'),
      },
    },
    overlay: {
      select: { borderRadius: c('radius'), shadow: 'none' },
      popover: { borderRadius: c('radius'), shadow: 'none' },
      modal: { borderRadius: c('radius'), shadow: 'none' },
      navigation: { shadow: 'none' },
    },
    colorScheme: {
      light: {
        surface: {
          0: c('surface-0'),
          50: c('surface-50'),
          100: c('surface-100'),
          200: c('surface-200'),
          300: c('surface-300'),
          400: c('surface-400'),
          500: c('surface-500'),
          600: c('surface-600'),
          700: c('surface-700'),
          800: c('surface-800'),
          900: c('surface-900'),
          950: c('surface-950'),
        },
        primary: {
          color: c('accent'),
          contrastColor: c('on-accent'),
          hoverColor: c('accent-hover'),
          activeColor: c('accent-active'),
        },
        highlight: {
          background: c('accent-soft'),
          focusBackground: c('accent-100'),
          color: c('accent'),
          focusColor: c('accent-hover'),
        },
        mask: {
          background: c('backdrop'),
          color: c('surface-0'),
        },
        formField: {
          background: c('surface-0'),
          disabledBackground: c('surface-200'),
          filledBackground: c('surface-50'),
          filledHoverBackground: c('surface-50'),
          filledFocusBackground: c('surface-50'),
          borderColor: c('border'),
          hoverBorderColor: c('border-strong'),
          focusBorderColor: c('accent'),
          invalidBorderColor: c('danger'),
          color: c('text'),
          disabledColor: c('surface-500'),
          placeholderColor: c('placeholder'),
          invalidPlaceholderColor: c('danger'),
          floatLabelColor: c('text-muted'),
          floatLabelFocusColor: c('accent'),
          floatLabelActiveColor: c('text-muted'),
          floatLabelInvalidColor: c('danger'),
          iconColor: c('surface-500'),
          shadow: 'none',
        },
        text: {
          color: c('text'),
          hoverColor: c('accent'),
          mutedColor: c('text-muted'),
          hoverMutedColor: c('text'),
        },
        content: {
          background: c('surface'),
          hoverBackground: c('surface-hover'),
          borderColor: c('border'),
          color: c('text'),
          hoverColor: c('text'),
        },
        overlay: {
          select: {
            background: c('surface'),
            borderColor: c('border'),
            color: c('text'),
          },
          popover: {
            background: c('surface'),
            borderColor: c('border'),
            color: c('text'),
          },
          modal: {
            background: c('surface'),
            borderColor: c('border'),
            color: c('text'),
          },
        },
        list: {
          option: {
            focusBackground: c('surface-hover'),
            selectedBackground: c('accent-soft'),
            selectedFocusBackground: c('accent-100'),
            color: c('text'),
            focusColor: c('accent'),
            selectedColor: c('accent'),
            selectedFocusColor: c('accent-hover'),
            icon: {
              color: c('surface-500'),
              focusColor: c('accent'),
            },
          },
        },
        navigation: {
          item: {
            focusBackground: c('surface-hover'),
            activeBackground: c('accent-soft'),
            color: c('text'),
            focusColor: c('accent'),
            activeColor: c('accent'),
            icon: {
              color: c('surface-500'),
              focusColor: c('accent'),
              activeColor: c('accent'),
            },
          },
          submenuLabel: {
            color: c('text-muted'),
          },
          submenuIcon: {
            color: c('surface-500'),
            focusColor: c('accent'),
            activeColor: c('accent'),
          },
        },
      },
      dark: {
        surface: {
          0: c('surface-0'),
          50: c('surface-50'),
          100: c('surface-100'),
          200: c('surface-200'),
          300: c('surface-300'),
          400: c('surface-400'),
          500: c('surface-500'),
          600: c('surface-600'),
          700: c('surface-700'),
          800: c('surface-800'),
          900: c('surface-900'),
          950: c('surface-950'),
        },
        primary: {
          color: c('accent'),
          contrastColor: c('on-accent'),
          hoverColor: c('accent-hover'),
          activeColor: c('accent-active'),
        },
        highlight: {
          background: c('accent-soft'),
          focusBackground: c('accent-100'),
          color: c('accent'),
          focusColor: c('accent-hover'),
        },
        mask: {
          background: c('backdrop'),
          color: c('surface-0'),
        },
        formField: {
          background: c('surface-0'),
          disabledBackground: c('surface-200'),
          filledBackground: c('surface-50'),
          filledHoverBackground: c('surface-50'),
          filledFocusBackground: c('surface-50'),
          borderColor: c('border'),
          hoverBorderColor: c('border-strong'),
          focusBorderColor: c('accent'),
          invalidBorderColor: c('danger'),
          color: c('text'),
          disabledColor: c('surface-500'),
          placeholderColor: c('placeholder'),
          invalidPlaceholderColor: c('danger'),
          floatLabelColor: c('text-muted'),
          floatLabelFocusColor: c('accent'),
          floatLabelActiveColor: c('text-muted'),
          floatLabelInvalidColor: c('danger'),
          iconColor: c('surface-500'),
          shadow: 'none',
        },
        text: {
          color: c('text'),
          hoverColor: c('accent'),
          mutedColor: c('text-muted'),
          hoverMutedColor: c('text'),
        },
        content: {
          background: c('surface'),
          hoverBackground: c('surface-hover'),
          borderColor: c('border'),
          color: c('text'),
          hoverColor: c('text'),
        },
        overlay: {
          select: {
            background: c('surface'),
            borderColor: c('border'),
            color: c('text'),
          },
          popover: {
            background: c('surface'),
            borderColor: c('border'),
            color: c('text'),
          },
          modal: {
            background: c('surface'),
            borderColor: c('border'),
            color: c('text'),
          },
        },
        list: {
          option: {
            focusBackground: c('surface-hover'),
            selectedBackground: c('accent-soft'),
            selectedFocusBackground: c('accent-100'),
            color: c('text'),
            focusColor: c('accent'),
            selectedColor: c('accent'),
            selectedFocusColor: c('accent-hover'),
            icon: {
              color: c('surface-500'),
              focusColor: c('accent'),
            },
          },
        },
        navigation: {
          item: {
            focusBackground: c('surface-hover'),
            activeBackground: c('accent-soft'),
            color: c('text'),
            focusColor: c('accent'),
            activeColor: c('accent'),
            icon: {
              color: c('surface-500'),
              focusColor: c('accent'),
              activeColor: c('accent'),
            },
          },
          submenuLabel: {
            color: c('text-muted'),
          },
          submenuIcon: {
            color: c('surface-500'),
            focusColor: c('accent'),
            activeColor: c('accent'),
          },
        },
      },
    },
  },
  components: {
    button: {
      root: {
        borderRadius: c('radius'),
        raisedShadow: 'none',
        gap: '0.5rem',
      },
    },
    card: {
      root: {
        borderRadius: c('radius'),
        shadow: 'none',
      },
      body: {
        padding: '1.25rem',
      },
    },
    inputtext: {
      root: {
        borderRadius: c('radius'),
      },
    },
    select: {
      root: {
        borderRadius: c('radius'),
      },
    },
    tag: {
      root: {
        borderRadius: c('radius-sm'),
      },
    },
  },
})
