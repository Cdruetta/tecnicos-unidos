/** Única fuente de etiquetas legibles para valores crudos de la API. */

const ROLE_LABELS = {
  ADMIN: 'Administrador',
  USER: 'Usuario',
}

const STATUS_LABELS = {
  PENDIENTE: 'Pendiente de análisis',
  EN_ANALISIS: 'En análisis',
  PUBLICADO: 'Publicado',
  RECHAZADO: 'Rechazado',
  ERROR: 'Error',
}

const RESOURCE_TYPE_LABELS = {
  programa: 'Programa',
  driver: 'Driver',
  manual: 'Manual',
  iso: 'ISO',
  video: 'Vídeo',
  tutorial: 'Tutorial',
  script: 'Script',
  documento: 'Documento',
  otro: 'Otro',
}

const DOWNLOAD_RESULT_LABELS = {
  OK: 'Exitosa',
  ERROR: 'Fallida',
}

function labelFrom(labels, value) {
  if (value === null || value === undefined || value === '') return '—'
  return labels[value] ?? value
}

export function roleLabel(value) {
  return labelFrom(ROLE_LABELS, value)
}

export function statusLabel(value) {
  return labelFrom(STATUS_LABELS, value)
}

export function resourceTypeLabel(value) {
  return labelFrom(RESOURCE_TYPE_LABELS, value)
}

export function downloadResultLabel(value) {
  return labelFrom(DOWNLOAD_RESULT_LABELS, value)
}

/** Estados que la API puede devolver en un recurso. */
export const RESOURCE_STATUSES = Object.keys(STATUS_LABELS)
