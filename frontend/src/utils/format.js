/** Utilidades de formateo compartidas por todo el front. */

const LOCALE = 'es-AR'

/** Tamaño de archivo legible: 0 B, 1,5 MB, etc. */
export function formatSize(bytes) {
  if (!bytes) return '0 B'
  const units = ['B', 'KB', 'MB', 'GB']
  let value = bytes
  let unit = 0
  while (value >= 1024 && unit < units.length - 1) {
    value /= 1024
    unit++
  }
  return `${value.toFixed(unit === 0 ? 0 : 1)} ${units[unit]}`
}

/** Precio en pesos argentinos: $ 50.000. Las reglas sin precio muestran '—'. */
export function formatPrice(value) {
  if (value === null || value === undefined) return '—'
  return `$ ${new Intl.NumberFormat(LOCALE, { maximumFractionDigits: 0 }).format(value)}`
}

/** Fecha corta (dd/mm/aaaa). */
export function formatDate(iso) {
  if (!iso) return ''
  return new Date(iso).toLocaleDateString(LOCALE, {
    day: '2-digit',
    month: '2-digit',
    year: 'numeric',
  })
}

/** Fecha y hora locales. */
export function formatDateTime(iso) {
  if (!iso) return ''
  return new Date(iso).toLocaleString(LOCALE)
}

/** Corta un texto y agrega elipsis. */
export function truncate(text, length) {
  if (!text) return ''
  return text.length > length ? `${text.slice(0, length)}…` : text
}

/** Severidad visual de un estado de recurso. */
export function statusSeverity(status) {
  if (status === 'PUBLICADO') return 'success'
  if (status === 'RECHAZADO' || status === 'ERROR') return 'danger'
  return 'warn'
}
