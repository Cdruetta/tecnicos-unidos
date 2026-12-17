/** Extrae un mensaje legible de un error de axios (o de cualquier Error). */
export function errorMessage(error, fallback = 'No se pudo completar la operación.') {
  const detail = error?.response?.data?.detail
  if (typeof detail === 'string') return detail
  if (Array.isArray(detail)) {
    return detail.map((item) => item.msg || String(item)).join('. ')
  }
  return error?.message || fallback
}
